"""
CAD转换器配置文件
"""

import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent

# 日志配置
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "cad_converter.log"
LOG_LEVEL = "INFO"

# 支持的文件格式
SUPPORTED_INPUT_FORMATS = ['.dwg', '.dxf']
SUPPORTED_OUTPUT_FORMATS = ['.dxf', '.pdf']

# 转换后端配置
# LibreDWG配置（Linux）
LIBRE_DWG_PATH = "/usr/bin/dwg2dxf"  # Linux系统上的路径

# ODA File Converter配置（跨平台）
ODA_CONVERTER_PATH = None  # 会自动查找常见安装路径

# 输出质量配置
PDF_DPI = 300  # PDF导出DPI
PDF_PAPER_SIZE = 'A4'  # 默认纸张大小

# 临时文件目录
TEMP_DIR = BASE_DIR / "temp"

# 确保目录存在
LOG_DIR.mkdir(exist_ok=True)
TEMP_DIR.mkdir(exist_ok=True)
