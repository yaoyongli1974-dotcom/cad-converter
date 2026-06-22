"""
工具函数模块
"""

import logging
import os
import subprocess
from pathlib import Path
from typing import List, Optional


def setup_logging(log_file: Optional[str] = None, level: str = "INFO"):
    """设置日志"""
    if log_file is None:
        from .config import LOG_FILE, LOG_LEVEL
        log_file = LOG_FILE
        level = LOG_LEVEL

    log_dir = os.path.dirname(log_file)
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)

    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def validate_file(file_path: str, supported_formats: List[str]) -> bool:
    """验证文件是否存在且格式支持"""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")

    if path.suffix.lower() not in supported_formats:
        raise ValueError(f"不支持的文件格式: {path.suffix}，支持的格式: {supported_formats}")

    return True


def find_oda_converter() -> Optional[str]:
    """查找 ODA File Converter 可执行文件（跨平台，多重方法）"""
    from .config import ODA_CONVERTER_PATH

    # 方法1：优先使用配置文件中的路径
    if ODA_CONVERTER_PATH and os.path.exists(ODA_CONVERTER_PATH):
        return ODA_CONVERTER_PATH

    # 方法2：检查常见安装路径（带年份）
    if os.name == 'nt':
        import glob

        # 检查 C:\Program Files\ODA\ 下所有子目录
        oda_base = r"C:\Program Files\ODA"
        if os.path.exists(oda_base):
            # 用 glob 找所有 ODAFileConverter.exe
            pattern = os.path.join(oda_base, "**", "ODAFileConverter.exe")
            for match in glob.glob(pattern, recursive=True):
                if os.path.exists(match):
                    return match

        # 检查 x86 路径
        oda_base_x86 = r"C:\Program Files (x86)\ODA"
        if os.path.exists(oda_base_x86):
            pattern = os.path.join(oda_base_x86, "**", "ODAFileConverter.exe")
            for match in glob.glob(pattern, recursive=True):
                if os.path.exists(match):
                    return match

        # 方法3：用 where 命令递归搜索 C:\Program Files
        try:
            result = subprocess.run(
                ["where", "/r", r"C:\Program Files", "ODAFileConverter.exe"],
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip().split("\n")[0]
        except Exception:
            pass

        # 方法4：用 where 命令搜索 PATH
        try:
            result = subprocess.run(
                ["where", "ODAFileConverter"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip().split("\n")[0]
        except Exception:
            pass

    # Linux 路径
    linux_paths = [
        "/usr/bin/ODAFileConverter",
        "/opt/oda/converter/ODAFileConverter",
    ]
    for path in linux_paths:
        if os.path.exists(path):
            return path

    return None


def run_command(cmd: List[str], timeout: int = 300) -> tuple:
    """运行命令并返回结果"""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "命令执行超时"
    except Exception as e:
        return -1, "", str(e)


def get_file_size_mb(file_path: str) -> float:
    """获取文件大小（MB）"""
    return os.path.getsize(file_path) / (1024 * 1024)


def clean_temp_files(temp_dir: str):
    """清理临时文件"""
    import shutil
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
        os.makedirs(temp_dir, exist_ok=True)
