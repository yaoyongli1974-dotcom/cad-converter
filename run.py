#!/usr/bin/env python3
"""
CAD Converter - 运行启动器
替代 run_converter.bat，彻底避免 bat 编码问题。
"""

import os
import sys
import subprocess

# 系统 Python 3.11 路径
PY311 = r"C:\Users\YaoYongli\AppData\Local\Programs\Python\Python311\python.exe"

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    if not os.path.exists(PY311):
        print(f"ERROR: Python not found at:\n  {PY311}")
        print("Please edit run.py to set the correct path.")
        input("Press Enter to exit...")
        sys.exit(1)

    if len(sys.argv) == 1:
        # 无参数：显示帮助
        print("=" * 60)
        print("  CAD Converter - Run")
        print("=" * 60)
        print()
        print("Usage:")
        print(f"  {sys.argv[0]} input.dxf [-o output.pdf]")
        print(f"  {sys.argv[0]} --help")
        print()
        subprocess.run([PY311, "-m", "cad_converter.cli", "--help"])
        input("\nPress Enter to exit...")
        sys.exit(0)

    # 传参运行
    result = subprocess.run([PY311, "-m", "cad_converter.cli"] + sys.argv[1:])
    input("\nPress Enter to exit...")
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
