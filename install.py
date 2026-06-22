#!/usr/bin/env python3
"""
CAD Converter - Python 安装脚本 (替代 install.bat)
跨平台，无编码问题。
"""

import os
import sys
import subprocess
import webbrowser


def run(cmd, check=True, capture=False):
    """运行命令，返回 (returncode, stdout, stderr)"""
    print(f"\n>>> {' '.join(cmd)}")
    sys.stdout.flush()
    result = subprocess.run(cmd, capture_output=capture, text=True)
    if check and result.returncode != 0:
        print(f"ERROR: Command failed with return code {result.returncode}")
        if result.stderr:
            print(f"stderr: {result.stderr[:500]}")
        sys.exit(1)
    if capture and result.stdout:
        print(result.stdout[:2000])
    return result.returncode, result.stdout, result.stderr


def find_python():
    """查找可用的 Python 命令"""
    for exe in ["python", "python3", "py"]:
        try:
            subprocess.run([exe, "--version"], capture_output=True, check=True)
            return exe
        except (subprocess.CalledProcessError, FileNotFoundError):
            continue
    print("ERROR: Python not found. Please install Python 3.8+ first.")
    print("Download: https://www.python.org/downloads/")
    sys.exit(1)


def find_oda():
    """查找 ODA File Converter"""
    paths = [
        r"C:\Program Files\ODA\ODA File Converter 2024\ODAFileConverter.exe",
        r"C:\Program Files (x86)\ODA\ODA File Converter 2024\ODAFileConverter.exe",
        r"C:\Program Files\ODA\ODA File Converter 2025\ODAFileConverter.exe",
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return None


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    print("=" * 60)
    print("  CAD Converter - Windows Setup (Python Installer)")
    print("=" * 60)

    # ----------------------------------------------------------
    # [1/5] 检查 Python
    # ----------------------------------------------------------
    print("\n[1/5] Checking Python...")
    py = find_python()
    subprocess.run([py, "--version"])

    # ----------------------------------------------------------
    # [2/5] 安装 pip 依赖
    # ----------------------------------------------------------
    print("\n[2/5] Installing Python dependencies...")
    req_file = os.path.join(script_dir, "cad_converter", "requirements.txt")
    if not os.path.exists(req_file):
        print(f"ERROR: Requirements file not found: {req_file}")
        sys.exit(1)
    run([py, "-m", "pip", "install", "-r", req_file])

    # ----------------------------------------------------------
    # [3/5] 安装 cad_converter 包
    # ----------------------------------------------------------
    print("\n[3/5] Installing CAD Converter package...")
    run([py, "-m", "pip", "install", "-e", script_dir])

    # ----------------------------------------------------------
    # [4/5] 检测 ODA File Converter
    # ----------------------------------------------------------
    print("\n[4/5] Checking ODA File Converter (for DWG support)...")
    oda_path = find_oda()

    ODA_URL = "https://www.opendesign.com/guestfiles/oda_file_converter"

    if oda_path:
        print(f"  ODA File Converter found: {oda_path}")
        oda_ok = True
    else:
        print("  ODA File Converter NOT found.")
        print("  DWG-to-DXF conversion requires ODA File Converter.")
        print()
        print("  To install:")
        print("  1. Visit: " + ODA_URL)
        print("  2. Register for a free account")
        print("  3. Download and install ODA File Converter")
        print()
        answer = input("  Open download page now? [y/N]: ").strip().lower()
        if answer == "y":
            print("  Opening browser...")
            webbrowser.open(ODA_URL)
            input("  After installing, press Enter to re-check...")
            oda_path = find_oda()
            if oda_path:
                print(f"  ODA File Converter detected: {oda_path}")
                oda_ok = True
            else:
                print("  ODA File Converter still not found.")
                print("  You can install it later.")
                oda_ok = False
        else:
            print("  Skipped. You can install ODA later.")
            oda_ok = False

    # ----------------------------------------------------------
    # [5/5] 运行测试
    # ----------------------------------------------------------
    print("\n[5/5] Running tests...")
    test_script = os.path.join(script_dir, "test_converter.py")
    if os.path.exists(test_script):
        run([py, test_script])
    else:
        print("  test_converter.py not found, skipping tests.")

    # ----------------------------------------------------------
    # 完成摘要
    # ----------------------------------------------------------
    print("\n" + "=" * 60)
    print("  Installation Complete!")
    print("=" * 60)
    print()

    if oda_ok:
        print("  ODA File Converter: Installed (DWG conversion ready)")
    else:
        print("  ODA File Converter: Not installed")
        print("    Install from: " + ODA_URL)
        print("    (DWG-to-DXF conversion will be unavailable)")

    print()
    print("  Next Steps:")
    print('    1. Try the CLI: python -m cad_converter.cli --help')
    print('    2. Convert a DXF file: python -m cad_converter.cli input.dxf -o output.pdf')
    print('    3. Run examples: python examples/demo.py')
    print()
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
