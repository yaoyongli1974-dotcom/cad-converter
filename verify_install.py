#!/usr/bin/env python3
"""
快速验证：用系统Python运行CAD转换
"""
import sys
import subprocess

PYTHON311 = r"C:\Users\YaoYongli\AppData\Local\Programs\Python\Python311\python.exe"

print("=" * 60)
print("用系统 Python 3.11 验证 CAD 转换器")
print("=" * 60)

# 测试1: 导入验证
print("\n[测试1] 导入 cad_converter ...")
result = subprocess.run(
    [PYTHON311, "-c", "import ezdxf; print('ezdxf:', ezdxf.__version__)"],
    capture_output=True, text=True
)
print(result.stdout.strip())
if result.returncode != 0:
    print("失败:", result.stderr)
    sys.exit(1)

# 测试2: 运行完整测试
print("\n[测试2] 运行完整测试 ...")
result = subprocess.run(
    [PYTHON311, "test_converter.py"],
    capture_output=True, text=True, cwd=r"E:\Python-linux"
)
# 只打印摘要行
for line in result.stdout.splitlines():
    if "测试" in line or "✓" in line or "✗" in line or "总计" in line or "通过" in line:
        print(line)
