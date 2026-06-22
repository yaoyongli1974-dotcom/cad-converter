#!/usr/bin/env python3
"""
CAD文件转换器 - 命令行界面
"""

import argparse
import sys
import os
from pathlib import Path
from typing import List

from .converter import CADConverter
from .utils import setup_logging


def print_progress(progress: float, current_file: str, success: bool):
    """打印进度"""
    status = "✓" if success else "✗"
    print(f"[{progress:5.1f}%] {status} {current_file}")


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="CAD文件转换工具 - 支持DWG到DXF/PDF转换",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 转换单个文件到DXF
  python -m cad_converter.cli input.dwg -o output.dxf

  # 转换单个文件到PDF
  python -m cad_converter.cli input.dwg -o output.pdf

  # 批量转换目录中的所有DWG文件
  python -m cad_converter.cli -d ./cad_files -o ./output -f pdf

  # 递归转换目录
  python -m cad_converter.cli -d ./cad_files -o ./output -f dxf -r
        """
    )

    parser.add_argument(
        "input",
        nargs="?",
        help="输入文件或目录"
    )

    parser.add_argument(
        "-o", "--output",
        help="输出文件或目录"
    )

    parser.add_argument(
        "-f", "--format",
        choices=['dxf', 'pdf'],
        default='dxf',
        help="输出格式 (默认: dxf)"
    )

    parser.add_argument(
        "-d", "--directory",
        help="批量转换：输入目录"
    )

    parser.add_argument(
        "-r", "--recursive",
        action="store_true",
        help="递归处理子目录"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="详细输出"
    )

    parser.add_argument(
        "--log-level",
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help="日志级别"
    )

    args = parser.parse_args()

    # 检查参数
    if not args.input and not args.directory:
        parser.print_help()
        sys.exit(1)

    # 初始化转换器
    log_level = "DEBUG" if args.verbose else args.log_level
    converter = CADConverter(log_level=log_level)

    try:
        if args.directory:
            # 批量转换目录
            output_dir = args.output or "./output"
            print(f"批量转换目录: {args.directory}")
            print(f"输出目录: {output_dir}")
            print(f"输出格式: {args.format.upper()}")
            print("-" * 60)

            results = converter.convert_directory(
                args.directory,
                output_dir,
                f".{args.format}",
                recursive=args.recursive
            )

            print("-" * 60)
            print(f"转换完成!")
            print(f"成功: {len(results['success'])} 个文件")
            print(f"失败: {len(results['failed'])} 个文件")

            if results['failed']:
                print("\n失败的文件:")
                for f in results['failed']:
                    print(f"  - {f}")

        else:
            # 转换单个文件
            output_format = f".{args.format}"
            output_file = args.output

            if output_file is None:
                input_path = Path(args.input)
                output_file = input_path.parent / f"{input_path.stem}{output_format}"

            print(f"转换: {args.input} -> {output_file}")

            success = converter.convert(
                args.input,
                str(output_file),
                output_format
            )

            if success:
                print("✓ 转换成功!")
                sys.exit(0)
            else:
                print("✗ 转换失败!")
                sys.exit(1)

    except KeyboardInterrupt:
        print("\n用户中断")
        sys.exit(130)
    except Exception as e:
        print(f"错误: {str(e)}")
        sys.exit(1)
    finally:
        converter.cleanup()


if __name__ == "__main__":
    main()
