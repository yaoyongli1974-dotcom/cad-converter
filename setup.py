"""
CAD Converter Setup Script
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="cad-converter",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="CAD文件转换工具 - 支持DWG到DXF/PDF转换",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/cad-converter",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Graphics :: Graphics Conversion",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "ezdxf>=1.0.0",
        "matplotlib>=3.5.0",
        "colorlog>=6.0.0",
        "tqdm>=4.60.0",
    ],
    extras_require={
        "auto": ["pyautocad>=0.5.0"],
    },
    entry_points={
        "console_scripts": [
            "cad-convert=cad_converter.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "cad_converter": ["config/*.json", "data/*"],
    },
)
