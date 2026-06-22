# CAD转换程序 - 快速开始指南

## 📦 项目已创建完成！

我已经为你开发了一个功能完整的CAD文件转换程序，支持：
- ✅ DWG → DXF 转换
- ✅ DWG/DXF → PDF 转换
- ✅ 批量转换
- ✅ 命令行界面
- ✅ Python API

## 🚀 快速开始

### 1. 安装依赖

**Windows:**
```bash
# 双击运行安装脚本
install.bat
```

**Linux/macOS:**
```bash
chmod +x install.sh
./install.sh
```

**或手动安装:**
```bash
pip install -r cad_converter/requirements.txt
pip install -e .
```

### 2. 安装CAD转换工具（必需）

要转换DWG文件，需要安装以下工具之一：

**选项A: ODA File Converter（推荐，跨平台）**
- 下载: https://www.opendesign.com/oda_file_converter
- 支持DWG到DXF转换
- 跨平台支持

**选项B: LibreDWG（Linux开源）**
```bash
# Ubuntu/Debian
sudo apt-get install libredwg-utils

# Fedora
sudo dnf install libredwg-tools
```

**选项C: LibreCAD（用于PDF转换）**
```bash
# Ubuntu/Debian
sudo apt-get install librecad

# macOS
brew install librecad
```

### 3. 使用程序

#### 命令行使用

```bash
# 转换单个文件 DWG → DXF
python -m cad_converter.cli input.dwg -o output.dxf

# 转换单个文件 DWG → PDF
python -m cad_converter.cli input.dwg -o output.pdf

# 批量转换目录
python -m cad_converter.cli -d ./cad_files -o ./output -f pdf

# 递归转换（包括子目录）
python -m cad_converter.cli -d ./cad_files -o ./output -f dxf -r

# 查看帮助
python -m cad_converter.cli --help
```

#### Python API使用

```python
from cad_converter import CADConverter

# 创建转换器
converter = CADConverter(log_level="INFO")

# 转换单个文件
success = converter.convert("input.dwg", "output.dxf")
if success:
    print("转换成功!")

# 批量转换
results = converter.batch_convert(
    input_files=["file1.dwg", "file2.dwg"],
    output_dir="./output",
    output_format=".pdf"
)

print(f"成功: {len(results['success'])}")
print(f"失败: {len(results['failed'])}")

# 清理
converter.cleanup()
```

### 4. 运行示例

```bash
# 运行示例程序
python examples/demo.py

# 运行测试
python test_converter.py
```

## 📁 项目结构

```
Python-linux/
├── cad_converter/          # 主程序包
│   ├── __init__.py        # 包初始化
│   ├── converter.py        # 主转换器类
│   ├── dwg_to_dxf.py      # DWG→DXF转换
│   ├── to_pdf.py          # 到PDF转换
│   ├── cli.py             # 命令行界面
│   ├── utils.py           # 工具函数
│   ├── config.py          # 配置文件
│   └── requirements.txt   # Python依赖
├── examples/              # 示例文件
│   └── demo.py           # 使用示例
├── README.md              # 详细文档
├── QUICKSTART.md          # 本文件
├── setup.py               # 安装脚本
├── test_converter.py      # 测试脚本
├── install.bat            # Windows安装脚本
└── install.sh             # Linux安装脚本
```

## ⚙️ 配置

编辑 `cad_converter/config.py` 自定义配置：

```python
# PDF导出质量
PDF_DPI = 300

# 日志配置
LOG_LEVEL = "INFO"
LOG_FILE = "logs/cad_converter.log"

# 转换工具路径（可选）
LIBRE_DWG_PATH = "/usr/bin/dwg2dxf"
ODA_CONVERTER_PATH = None  # 自动查找
```

## 🔍 验证安装

运行测试脚本验证安装：

```bash
python test_converter.py
```

应该看到类似输出：
```
============================================================
测试1: 导入模块
✓ 所有模块导入成功

测试2: 查找ODA File Converter
✓ 找到ODA File Converter: C:\Program Files\ODA\...

测试3: 初始化转换器
✓ CADConverter初始化成功

...
```

## ⚠️ 常见问题

### Q: 转换DWG文件失败？
**A:** 需要安装ODA File Converter或LibreDWG。程序会自动查找这些工具。

### Q: PDF转换后图形不完整？
**A:** 尝试安装LibreCAD作为后备方案，或调整`config.py`中的DPI设置。

### Q: 批量转换很慢？
**A:** CAD文件转换比较耗时，使用 `-v` 参数查看进度。

## 📝 下一步

1. **安装转换工具** - 安装ODA File Converter或LibreDWG
2. **准备测试文件** - 准备一些DWG文件进行测试
3. **运行示例** - 执行 `python examples/demo.py`
4. **阅读文档** - 查看 `README.md` 了解详细功能

## 🎯 使用示例

```bash
# 示例1: 转换单个DWG到DXF
python -m cad_converter.cli drawing.dwg -o drawing.dxf

# 示例2: 转换DWG到PDF
python -m cad_converter.cli drawing.dwg -o drawing.pdf

# 示例3: 批量转换所有DWG文件到PDF
mkdir output
python -m cad_converter.cli -d ./dwg_files -o ./output -f pdf -v

# 示例4: 递归转换（包括子目录）
python -m cad_converter.cli -d ./projects -o ./output -f dxf -r
```

## 📞 需要帮助？

- 查看 `README.md` 了解详细文档
- 运行 `python -m cad_converter.cli --help` 查看命令行帮助
- 检查日志文件 `logs/cad_converter.log`

---

**祝你使用愉快！** 🎉
