"""
CAD主转换器类
整合所有转换功能
"""

import os
from pathlib import Path
from typing import List, Optional, Callable
import logging

from .dwg_to_dxf import DWGToDXFConverter
from .to_pdf import CADToPDFConverter
from .utils import setup_logging, validate_file, clean_temp_files
from .config import SUPPORTED_INPUT_FORMATS, SUPPORTED_OUTPUT_FORMATS, TEMP_DIR


class CADConverter:
    """CAD文件转换器主类"""

    def __init__(self, log_level: str = "INFO"):
        """
        初始化转换器

        Args:
            log_level: 日志级别
        """
        self.logger = setup_logging(level=log_level)
        self.dwg_to_dxf = DWGToDXFConverter(self.logger)
        self.to_pdf = CADToPDFConverter(self.logger)
        self.conversion_methods = {
            '.dwg': self._convert_dwg,
            '.dxf': self._convert_dxf,
        }

    def _convert_dwg(self, input_file: str, output_file: str,
                     output_format: str) -> bool:
        """转换DWG文件"""
        if output_format == '.dxf':
            # DWG -> DXF
            return self.dwg_to_dxf.convert(input_file, output_file)

        elif output_format == '.pdf':
            # DWG -> PDF (通过DXF中转)
            return self.to_pdf.convert_dwg_to_pdf_via_dxf(
                input_file, output_file, self.dwg_to_dxf
            )

        return False

    def _convert_dxf(self, input_file: str, output_file: str,
                     output_format: str) -> bool:
        """转换DXF文件"""
        if output_format == '.dxf':
            # DXF -> DXF (复制或版本转换)
            self.logger.info("DXF到DXF转换（复制文件）")
            import shutil
            shutil.copy2(input_file, output_file)
            return True

        elif output_format == '.pdf':
            # DXF -> PDF
            return self.to_pdf.convert_dxf_to_pdf_with_ezdxf(
                input_file, output_file
            )

        return False

    def convert(self, input_file: str, output_file: Optional[str] = None,
                output_format: Optional[str] = None) -> bool:
        """
        转换CAD文件

        Args:
            input_file: 输入文件路径
            output_file: 输出文件路径（可选，自动生成）
            output_format: 输出格式（可选，从output_file推断）

        Returns:
            bool: 转换是否成功
        """
        try:
            # 验证输入文件
            input_path = Path(input_file)
            if not input_path.exists():
                raise FileNotFoundError(f"输入文件不存在: {input_file}")

            input_ext = input_path.suffix.lower()
            if input_ext not in SUPPORTED_INPUT_FORMATS:
                raise ValueError(f"不支持的输入格式: {input_ext}")

            # 确定输出路径和格式
            if output_file is None:
                # 自动生成输出文件名
                if output_format is None:
                    # 默认转换为DXF
                    output_format = '.dxf'
                output_file = input_path.parent / f"{input_path.stem}{output_format}"
            else:
                output_file = Path(output_file)

            # 确定输出格式
            if output_format is None:
                output_format = output_file.suffix.lower()

            if output_format not in SUPPORTED_OUTPUT_FORMATS:
                raise ValueError(f"不支持的输出格式: {output_format}")

            # 确保输出目录存在
            output_file.parent.mkdir(parents=True, exist_ok=True)

            # 执行转换
            self.logger.info(f"开始转换: {input_file} -> {output_file}")
            result = self.conversion_methods[input_ext](
                str(input_path), str(output_file), output_format
            )

            if result:
                self.logger.info(f"转换成功: {output_file}")
            else:
                self.logger.error(f"转换失败")

            return result

        except Exception as e:
            self.logger.error(f"转换出错: {str(e)}")
            return False

    def batch_convert(self, input_files: List[str],
                      output_dir: str,
                      output_format: str,
                      progress_callback: Optional[Callable] = None) -> dict:
        """
        批量转换文件

        Args:
            input_files: 输入文件列表
            output_dir: 输出目录
            output_format: 输出格式
            progress_callback: 进度回调函数

        Returns:
            dict: {'success': [...], 'failed': [...]}
        """
        results = {'success': [], 'failed': []}

        total = len(input_files)
        for i, input_file in enumerate(input_files):
            try:
                input_path = Path(input_file)
                output_file = Path(output_dir) / f"{input_path.stem}{output_format}"

                success = self.convert(input_file, str(output_file))

                if success:
                    results['success'].append(input_file)
                else:
                    results['failed'].append(input_file)

                # 调用进度回调
                if progress_callback:
                    progress = (i + 1) / total * 100
                    progress_callback(progress, input_file, success)

            except Exception as e:
                self.logger.error(f"处理文件失败 {input_file}: {str(e)}")
                results['failed'].append(input_file)

        self.logger.info(
            f"批量转换完成: 成功 {len(results['success'])}, "
            f"失败 {len(results['failed'])}"
        )

        return results

    def convert_directory(self, input_dir: str, output_dir: str,
                          output_format: str,
                          recursive: bool = False) -> dict:
        """
        转换目录中的所有CAD文件

        Args:
            input_dir: 输入目录
            output_dir: 输出目录
            output_format: 输出格式
            recursive: 是否递归处理子目录

        Returns:
            dict: 转换结果
        """
        input_path = Path(input_dir)
        if not input_path.exists():
            raise FileNotFoundError(f"输入目录不存在: {input_dir}")

        # 查找所有CAD文件
        pattern = "**/*" if recursive else "*"
        input_files = []
        for ext in SUPPORTED_INPUT_FORMATS:
            input_files.extend(input_path.glob(f"{pattern}{ext}"))
            input_files.extend(input_path.glob(f"{pattern}{ext.upper()}"))

        input_files = [str(f) for f in input_files]

        self.logger.info(f"找到 {len(input_files)} 个CAD文件")

        return self.batch_convert(input_files, output_dir, output_format)

    def cleanup(self):
        """清理临时文件"""
        from .config import TEMP_DIR
        clean_temp_files(str(TEMP_DIR))
        self.logger.info("临时文件清理完成")
