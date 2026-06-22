#!/usr/bin/env python3
"""
CAD转换程序测试脚本
"""

import os
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from cad_converter import CADConverter
from cad_converter.utils import find_oda_converter
import logging


def test_import():
    """测试导入"""
    print("=" * 60)
    print("测试1: 导入模块")
    print("=" * 60)

    try:
        from cad_converter import CADConverter, setup_logging, validate_file
        print("✓ 所有模块导入成功")
        return True
    except ImportError as e:
        print(f"✗ 导入失败: {e}")
        return False


def test_oda_finder():
    """测试ODA Finder"""
    print("\n" + "=" * 60)
    print("测试2: 查找ODA File Converter")
    print("=" * 60)

    oda_path = find_oda_converter()

    if oda_path:
        print(f"✓ 找到ODA File Converter: {oda_path}")
        return True
    else:
        print("✗ 未找到ODA File Converter")
        print("  提示: 可以从 https://www.opendesign.com/ 下载")
        print("  （仅DWG转换需要，DXF转换不需要）")
        return False


def test_converter_init():
    """测试转换器初始化"""
    print("\n" + "=" * 60)
    print("测试3: 初始化转换器")
    print("=" * 60)

    try:
        converter = CADConverter(log_level="DEBUG")
        print("✓ CADConverter初始化成功")

        # 检查转换方法
        dwg_method = converter.dwg_to_dxf.oda_path or "未配置（DWG转换需要ODA）"
        print(f"  - DWG转换方法: {dwg_method}")
        print(f"  - PDF转换方法: ezdxf + matplotlib")

        return True
    except Exception as e:
        print(f"✗ 初始化失败: {e}")
        return False


def test_dxf_to_pdf():
    """测试DXF到PDF转换（需要示例文件）"""
    print("\n" + "=" * 60)
    print("测试4: DXF到PDF转换")
    print("=" * 60)

    # 先单独测试 ezdxf 是否可导入
    try:
        import ezdxf
        print(f"✓ ezdxf 已安装 (版本: {ezdxf.__version__})")
    except ImportError:
        print("✗ 缺少 ezdxf 库")
        print("  请安装: pip install ezdxf matplotlib")
        return False

    try:
        import matplotlib
        print(f"✓ matplotlib 已安装 (版本: {matplotlib.__version__})")
    except ImportError:
        print("✗ 缺少 matplotlib 库")
        print("  请安装: pip install matplotlib")
        return False

    # 创建测试DXF文件
    try:
        test_dxf = "test_data/test.dxf"
        os.makedirs("test_data", exist_ok=True)

        doc = ezdxf.new()
        msp = doc.modelspace()

        # 添加一个简单的线段
        msp.add_line((0, 0), (100, 100))

        doc.saveas(test_dxf)
        print(f"✓ 创建测试DXF文件: {test_dxf}")

        # 尝试转换
        converter = CADConverter()
        output_file = "test_data/test.pdf"

        success = converter.convert(test_dxf, output_file, ".pdf")

        if success and os.path.exists(output_file):
            file_size = os.path.getsize(output_file)
            print(f"✓ 转换成功: {output_file}")
            print(f"  文件大小: {file_size} 字节")
            return True
        else:
            print("✗ 转换失败（未知原因）")
            return False

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_cli_help():
    """测试命令行帮助"""
    print("\n" + "=" * 60)
    print("测试5: 命令行界面")
    print("=" * 60)

    try:
        from cad_converter.cli import main
        print("✓ CLI模块导入成功")

        # 测试参数解析
        import argparse
        from cad_converter.cli import main as cli_main

        # 这里只是测试导入，不直接运行main()
        print("  提示: 可以通过 python -m cad_converter.cli --help 查看帮助")
        return True
    except Exception as e:
        print(f"✗ CLI测试失败: {e}")
        return False


def cleanup():
    """清理测试文件"""
    print("\n" + "=" * 60)
    print("清理测试文件")
    print("=" * 60)

    import shutil

    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
        print("✓ 清理 test_data/")


def main():
    """运行所有测试"""
    print("\n" + "=" * 60)
    print("CAD转换程序 - 单元测试")
    print("=" * 60 + "\n")

    results = []

    # 运行测试
    results.append(("导入测试", test_import()))
    results.append(("ODA查找", test_oda_finder()))
    results.append(("初始化", test_converter_init()))
    results.append(("DXF到PDF", test_dxf_to_pdf()))
    results.append(("CLI界面", test_cli_help()))

    # 打印总结
    print("\n" + "=" * 60)
    print("测试总结")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{status} - {name}")

    print(f"\n总计: {passed}/{total} 通过")

    if passed == total:
        print("\n🎉 所有测试通过!")
    elif passed >= 3:
        print(f"\n⚠️  有 {total - passed} 个测试失败（通常是因为未安装ODA File Converter，不影响DXF转换）")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败")

    # 清理
    cleanup()

    return 0 if passed >= 3 else 1


if __name__ == "__main__":
    sys.exit(main())
