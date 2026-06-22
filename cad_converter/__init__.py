"""
CAD文件转换程序
支持DWG到DXF和PDF的格式转换
"""

from .converter import CADConverter
from .utils import setup_logging, validate_file

__version__ = "1.0.0"
__all__ = ['CADConverter', 'setup_logging', 'validate_file']
