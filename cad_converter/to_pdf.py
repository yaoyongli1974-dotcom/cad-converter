"""
CAD到PDF转换模块
"""

import os
import subprocess
from pathlib import Path
from typing import Optional
import logging

from .utils import run_command, validate_file
from .config import PDF_DPI, PDF_PAPER_SIZE


class CADToPDFConverter:
    """CAD到PDF转换器"""

    def __init__(self, logger=None):
        self.logger = logger or logging.getLogger(__name__)

    def convert_dxf_to_pdf_with_ezdxf(self, input_file: str, output_file: str) -> bool:
        """
        使用ezdxf和matplotlib将DXF转换为PDF
        """
        try:
            import ezdxf
            import matplotlib.pyplot as plt
            from ezdxf.addons.drawing import RenderContext, Frontend
            from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

            # 读取DXF文件
            doc = ezdxf.readfile(input_file)
            msp = doc.modelspace()

            # 创建matplotlib图形
            fig = plt.figure(dpi=PDF_DPI)
            ax = fig.add_axes([0, 0, 1, 1])
            ctx = RenderContext(doc)
            out = MatplotlibBackend(ax)
            Frontend(ctx, out).draw_layout(msp, finalize=True)

            # 保存为PDF
            plt.savefig(output_file, format='pdf', dpi=PDF_DPI)
            plt.close()

            self.logger.info(f"DXF到PDF转换成功: {input_file} -> {output_file}")
            return True

        except ImportError:
            self.logger.error("缺少必要的库: ezdxf, matplotlib")
            self.logger.info("请安装: pip install ezdxf matplotlib")
            return False
        except Exception as e:
            self.logger.error(f"DXF到PDF转换失败: {str(e)}")
            return False

    def convert_with_librecad(self, input_file: str, output_file: str) -> bool:
        """
        使用LibreCAD命令行工具进行转换
        """
        # LibreCAD命令行: librecad -autostart script.lff -exitonsave input.dxf
        # 需要通过脚本实现导出PDF

        script_content = f"""
open "{input_file}"
export "{output_file}"
quit
"""

        script_file = input_file + ".lff"
        with open(script_file, 'w') as f:
            f.write(script_content)

        cmd = ["librecad", "-autostart", script_file, "-exitonsave"]

        return_code, stdout, stderr = run_command(cmd)

        # 清理脚本文件
        if os.path.exists(script_file):
            os.remove(script_file)

        if return_code == 0:
            self.logger.info(f"LibreCAD转换成功: {input_file} -> {output_file}")
            return True
        else:
            self.logger.error(f"LibreCAD转换失败: {stderr}")
            return False

    def convert_dwg_to_pdf_via_dxf(self, input_file: str, output_file: str,
                                    dwg_converter=None) -> bool:
        """
        先将DWG转换为DXF，再转换为PDF
        """
        import tempfile

        # 创建临时DXF文件
        temp_dxf = tempfile.mktemp(suffix='.dxf')

        try:
            # 转换DWG到DXF
            if dwg_converter is None:
                from .dwg_to_dxf import DWGToDXFConverter
                dwg_converter = DWGToDXFConverter(self.logger)

            if not dwg_converter.convert(input_file, temp_dxf):
                self.logger.error("DWG到DXF转换失败")
                return False

            # 转换DXF到PDF
            return self.convert_dxf_to_pdf_with_ezdxf(temp_dxf, output_file)

        finally:
            # 清理临时文件
            if os.path.exists(temp_dxf):
                os.remove(temp_dxf)

    def convert(self, input_file: str, output_file: str,
                method: str = "auto", dwg_converter=None) -> bool:
        """
        转换CAD文件到PDF
        method: 'auto', 'ezdxf', 'librecad', 'via_dxf'
        """
        try:
            input_ext = Path(input_file).suffix.lower()

            if input_ext == '.dxf':
                # DXF文件转换
                if method == "auto" or method == "ezdxf":
                    return self.convert_dxf_to_pdf_with_ezdxf(input_file, output_file)
                elif method == "librecad":
                    return self.convert_with_librecad(input_file, output_file)
                else:
                    self.logger.error(f"不支持的DXF转换方法: {method}")
                    return False

            elif input_ext == '.dwg':
                # DWG文件，先转为DXF再转PDF
                return self.convert_dwg_to_pdf_via_dxf(input_file, output_file, dwg_converter)

            else:
                self.logger.error(f"不支持的输入格式: {input_ext}")
                return False

        except Exception as e:
            self.logger.error(f"转换过程出错: {str(e)}")
            return False
