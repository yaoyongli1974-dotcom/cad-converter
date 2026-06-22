"""
DWG到DXF转换模块
使用ezdxf.addons.odafc调用ODA File Converter进行转换
"""

import os
from pathlib import Path
from typing import Optional
import logging

from .utils import find_oda_converter


class DWGToDXFConverter:
    """DWG到DXF转换器 - 基于ezdxf的odafc模块"""

    def __init__(self, logger=None):
        self.logger = logger or logging.getLogger(__name__)
        self.oda_path = None

    def _configure_odafc(self) -> bool:
        """配置ezdxf的ODA路径，返回是否成功"""
        try:
            import ezdxf
            from ezdxf.addons import odafc

            # 查找ODA路径
            self.oda_path = find_oda_converter()
            if not self.oda_path:
                # 尝试用shutil.which查找
                import shutil
                self.oda_path = shutil.which("ODAFileConverter")

            if not self.oda_path:
                self.logger.error("ODA File Converter未找到")
                self.logger.info(
                    "请安装: https://www.opendesign.com/guestfiles/oda_file_converter"
                )
                return False

            # 配置到ezdxf
            ezdxf.options.set(
                'odafc-addon',
                'win_exec_path',
                f'"{self.oda_path}"'
            )

            if odafc.is_installed():
                self.logger.info(f"ODA已配置: {self.oda_path}")
                return True
            else:
                self.logger.error(f"ODA路径配置失败: {self.oda_path}")
                return False

        except ImportError as e:
            self.logger.error(f"缺少ezdxf库: {e}")
            return False
        except Exception as e:
            self.logger.error(f"配置ODA出错: {e}")
            return False

    def convert(self, input_file: str, output_file: str,
                version: str = "R2018") -> bool:
        """
        使用ODA File Converter将DWG转换为DXF

        Args:
            input_file: 输入DWG文件路径
            output_file: 输出DXF文件路径
            version: 输出版本号（如 R2013, R2018 等）

        Returns:
            是否成功
        """
        try:
            from ezdxf.addons import odafc

            # 确保输出目录存在
            output_path = Path(output_file).resolve()
            output_dir = output_path.parent
            if str(output_dir) != ".":
                output_dir.mkdir(parents=True, exist_ok=True)

            # 配置ODA
            if not self._configure_odafc():
                return False

            self.logger.info(f"转换: {input_file} -> {output_file}")

            # 执行转换（ezdxf的odafc会自动处理临时文件夹、参数构建等）
            odafc.convert(
                source=input_file,
                dest=output_file,
                version=version,
                audit=True,
                replace=True  # 如果输出文件已存在则覆盖
            )

            # 验证输出
            if output_path.exists():
                size = output_path.stat().st_size
                self.logger.info(
                    f"DWG->DXF转换成功! -> {output_path} ({size} bytes)"
                )
                return True
            else:
                self.logger.error("转换完成但输出文件不存在")
                return False

        except ImportError:
            self.logger.error(
                "缺少依赖库，请安装: pip install ezdxf"
            )
            return False
        except FileNotFoundError as e:
            self.logger.error(f"输入文件不存在: {e}")
            return False
        except Exception as e:
            self.logger.error(f"转换过程出错: {e}")
            import traceback
            self.logger.debug(traceback.format_exc())
            return False
