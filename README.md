# CAD文件转换程序

一个功能强大的CAD文件转换工具，支持DWG到DXF和PDF格式的转换。

## 功能特性

- ✅ **DWG转DXF** - 支持多种转换后端（LibreDWG、ODA File Converter）
- ✅ **DWG/DXF转PDF** - 使用ezdxf和matplotlib渲染
- ✅ **批量转换** - 支持单文件和批量目录转换
- ✅ **命令行界面** - 简单易用的CLI
- ✅ **Python API** - 可作为库集成到其他项目
- ✅ **跨平台支持** - Windows、Linux、macOS

## 安装

### 1. 安装Python依赖

```bash
pip install -r cad_converter/requirements.txt
```

或使用setup.py安装：

```bash
pip install -e .
```

### 2. 安装CAD转换工具（可选，但推荐）

#### 方案A：ODA File Converter（推荐，跨平台）

1. 访问 https://www.opendesign.com/oda_file_converter
2. 下载并安装ODA File Converter
3. 程序会自动查找安装路径

#### 方案B：LibreDWG（Linux开源方案）

```bash
# Ubuntu/Debian
sudo apt-get install libredwg-utils

# Fedora
sudo dnf install libredwg-tools

# Arch Linux
sudo pacman -S libredwg
```

#### 方案C：LibreCAD（用于PDF转换）

```bash
# Ubuntu/Debian
sudo apt-get install librecad

# macOS
brew install librecad

# Windows: 从 https://librecad.org/ 下载安装
```

## 使用方法

### 命令行使用

#### 1. 转换单个文件

```bash
# DWG转DXF
python -m cad_converter.cli input.dwg -o output.dxf

# DWG转PDF
python -m cad_converter.cli input.dwg -o output.pdf

# 使用简写
python -m cad_converter.cli input.dwg -o output.pdf -f pdf
```

#### 2. 批量转换目录

```bash
# 转换目录下所有CAD文件为PDF
python -m cad_converter.cli -d ./cad_files -o ./output -f pdf

# 递归转换（包括子目录）
python -m cad_converter.cli -d ./cad_files -o ./output -f dxf -r

# 详细输出
python -m cad_converter.cli -d ./cad_files -o ./output -f pdf -v
```

### Python API使用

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
    output_format=".pdf",
    progress_callback=print_progress
)

print(f"成功: {len(results['success'])}")
print(f"失败: {len(results['failed'])}")

# 转换整个目录
results = converter.convert_directory(
    input_dir="./cad_files",
    output_dir="./output",
    output_format=".dxf",
    recursive=True
)

# 清理临时文件
converter.cleanup()
```

## 支持的文件格式

### 输入格式
- `.dwg` - AutoCAD Drawing
- `.dxf` - Drawing Exchange Format

### 输出格式
- `.dxf` - Drawing Exchange Format
- `.pdf` - Portable Document Format

## 转换方法说明

### DWG到DXF

程序会按以下顺序尝试转换：

1. **ODA File Converter** - 功能强大，支持多种版本
2. **LibreDWG** - 开源方案（仅Linux）
3. **AutoCAD COM接口** - 需要安装AutoCAD（Windows）

### DWG/DXF到PDF

使用以下方法：

1. **ezdxf + matplotlib** - 开源方案，质量好
2. **LibreCAD** - 需要安装LibreCAD

## 配置

编辑 `cad_converter/config.py` 来自定义配置：

```python
# PDF导出质量
PDF_DPI = 300  # DPI
PDF_PAPER_SIZE = 'A4'  # 纸张大小

# 日志配置
LOG_LEVEL = "INFO"
LOG_FILE = "logs/cad_converter.log"

# 转换工具路径（可选，程序会自动查找）
LIBRE_DWG_PATH = "/usr/bin/dwg2dxf"
ODA_CONVERTER_PATH = None  # 自动查找
```

## 常见问题

### Q: 转换DWG文件失败？

**A:** 需要安装以下工具之一：
- ODA File Converter（推荐）
- LibreDWG（Linux）
- AutoCAD（Windows）

### Q: PDF转换后图形不完整？

**A:** 尝试调整DPI设置或安装LibreCAD作为后备方案。

### Q: 批量转换很慢？

**A:** 这是正常的，CAD文件转换比较耗时。可以使用 `-v` 参数查看进度。

## 技术栈

- **Python 3.8+**
- **ezdxf** - DXF文件处理
- **matplotlib** - PDF渲染
- **LibreDWG/ODA** - DWG转换后端

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 作者

Your Name - your.email@example.com

## 更新日志

### v1.0.0 (2024-01-01)
- 初始版本
- 支持DWG到DXF转换
- 支持DWG/DXF到PDF转换
- 支持批量转换
- 命令行界面
