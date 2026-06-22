#!/usr/bin/env python3
"""
CAD转换程序使用示例
"""

import sys
from pathlib import Path

# 添加父目录到路径，以便导入cad_converter
sys.path.insert(0, str(Path(__file__).parent.parent))

from cad_converter import CADConverter


def print_progress(progress, current_file, success):
    """进度回调函数"""
    status = "✓" if success else "✗"
    print(f"[{progress:5.1f}%] {status} {current_file}")


def example_1_single_file():
    """示例1: 转换单个文件"""
    print("=" * 60)
    print("示例1: 转换单个DWG文件到DXF")
    print("=" * 60)

    converter = CADConverter(log_level="INFO")

    # 转换DWG到DXF
    input_file = "examples/sample.dwg"  # 替换为实际文件
    output_file = "examples/output/sample.dxf"

    # 检查输入文件是否存在
    if not Path(input_file).exists():
        print(f"跳过: 示例文件不存在 {input_file}")
        print("请将实际的DWG文件放到 examples/sample.dwg")
        return

    success = converter.convert(input_file, output_file)

    if success:
        print(f"✓ 转换成功: {output_file}")
    else:
        print(f"✗ 转换失败")

    converter.cleanup()


def example_2_dwg_to_pdf():
    """示例2: DWG转PDF"""
    print("=" * 60)
    print("示例2: 转换DWG文件到PDF")
    print("=" * 60)

    converter = CADConverter(log_level="INFO")

    input_file = "examples/sample.dwg"  # 替换为实际文件
    output_file = "examples/output/sample.pdf"

    if not Path(input_file).exists():
        print(f"跳过: 示例文件不存在 {input_file}")
        return

    success = converter.convert(input_file, output_file, ".pdf")

    if success:
        print(f"✓ 转换成功: {output_file}")
    else:
        print(f"✗ 转换失败")

    converter.cleanup()


def example_3_batch_convert():
    """示例3: 批量转换"""
    print("=" * 60)
    print("示例3: 批量转换目录中的文件")
    print("=" * 60)

    converter = CADConverter(log_level="INFO")

    input_dir = "examples/input"  # 包含DWG文件的目录
    output_dir = "examples/output"

    if not Path(input_dir).exists():
        print(f"创建示例目录: {input_dir}")
        Path(input_dir).mkdir(parents=True, exist_ok=True)
        print(f"请将DWG文件放到: {input_dir}")

        # 创建示例文件列表（模拟）
        print("\n模拟批量转换...")
        fake_files = [
            "examples/input/file1.dwg",
            "examples/input/file2.dwg",
            "examples/input/file3.dxf",
        ]

        results = converter.batch_convert(
            input_files=fake_files,
            output_dir=output_dir,
            output_format=".dxf",
            progress_callback=print_progress
        )

        print(f"\n批量转换完成:")
        print(f"  成功: {len(results['success'])}")
        print(f"  失败: {len(results['failed'])}")
    else:
        # 实际批量转换
        results = converter.convert_directory(
            input_dir=input_dir,
            output_dir=output_dir,
            output_format=".pdf",
            recursive=False
        )

        print(f"\n批量转换完成:")
        print(f"  成功: {len(results['success'])}")
        print(f"  失败: {len(results['failed'])}")

    converter.cleanup()


def example_4_convert_directory():
    """示例4: 转换整个目录（递归）"""
    print("=" * 60)
    print("示例4: 递归转换目录")
    print("=" * 60)

    converter = CADConverter(log_level="INFO")

    input_dir = "examples/input"
    output_dir = "examples/output_recursive"

    if not Path(input_dir).exists():
        print(f"跳过: 目录不存在 {input_dir}")
        return

    results = converter.convert_directory(
        input_dir=input_dir,
        output_dir=output_dir,
        output_format=".dxf",
        recursive=True  # 递归处理子目录
    )

    print(f"\n递归转换完成:")
    print(f"  成功: {len(results['success'])}")
    print(f"  失败: {len(results['failed'])}")

    if results['failed']:
        print(f"\n失败的文件:")
        for f in results['failed']:
            print(f"  - {f}")

    converter.cleanup()


def example_5_python_api():
    """示例5: 使用Python API进行高级操作"""
    print("=" * 60)
    print("示例5: Python API高级用法")
    print("=" * 60)

    from cad_converter.utils import setup_logging
    import logging

    # 自定义日志
    logger = setup_logging(level="DEBUG")
    logger.debug("这是调试信息")

    converter = CADConverter(log_level="DEBUG")

    # 检查转换工具是否可用
    print("\n检查转换工具...")
    if converter.dwg_to_dxf.oda_path:
        print(f"✓ ODA File Converter: {converter.dwg_to_dxf.oda_path}")
    else:
        print("✗ ODA File Converter 未找到")

    if converter.dwg_to_dxf.libre_dwg_path and \
       __import__('os').path.exists(converter.dwg_to_dxf.libre_dwg_path):
        print(f"✓ LibreDWG: {converter.dwg_to_dxf.libre_dwg_path}")
    else:
        print("✗ LibreDWG 未找到")

    converter.cleanup()


def main():
    """运行所有示例"""
    print("\n" + "=" * 60)
    print("CAD文件转换程序 - 使用示例")
    print("=" * 60 + "\n")

    # 运行示例
    example_1_single_file()
    print()
    example_2_dwg_to_pdf()
    print()
    example_3_batch_convert()
    print()
    example_4_convert_directory()
    print()
    example_5_python_api()

    print("\n" + "=" * 60)
    print("所有示例运行完成!")
    print("=" * 60)


if __name__ == "__main__":
    main()
