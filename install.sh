#!/bin/bash

echo "============================================"
echo "CAD转换程序 - Linux/macOS安装脚本"
echo "============================================"
echo ""

echo "[1/5] 检查Python..."
python3 --version
if [ $? -ne 0 ]; then
    echo "错误: 未找到Python3，请先安装Python 3.8+"
    exit 1
fi

echo ""
echo "[2/5] 安装Python依赖..."
pip3 install -r cad_converter/requirements.txt
if [ $? -ne 0 ]; then
    echo "错误: 安装依赖失败"
    exit 1
fi

echo ""
echo "[3/5] 安装CAD转换程序..."
pip3 install -e .
if [ $? -ne 0 ]; then
    echo "错误: 安装程序失败"
    exit 1
fi

echo ""
echo "[4/5] 安装可选CAD工具 (Linux)..."
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "是否安装LibreDWG? (需要sudo权限) [y/N]"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        sudo apt-get update
        sudo apt-get install -y libredwg-utils
        echo "✓ LibreDWG安装完成"
    fi

    echo ""
    echo "是否安装LibreCAD? [y/N]"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        sudo apt-get install -y librecad
        echo "✓ LibreCAD安装完成"
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "是否使用Homebrew安装LibreCAD? [y/N]"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        brew install librecad
        echo "✓ LibreCAD安装完成"
    fi
fi

echo ""
echo "[5/5] 运行测试..."
python3 test_converter.py

echo ""
echo "============================================"
echo "安装完成!"
echo "============================================"
echo ""
echo "下一步:"
echo "1. (可选) 安装ODA File Converter:"
echo "   https://www.opendesign.com/"
echo ""
echo "2. 使用示例:"
echo "   python3 -m cad_converter.cli --help"
echo "   python3 examples/demo.py"
echo ""
echo "3. 快速开始:"
echo "   python3 -m cad_converter.cli input.dwg -o output.dxf"
echo ""
