#!/bin/bash

# MD2LaTeX 安装脚本
# 适用于 macOS 和 Linux 系统

echo "=== MD2LaTeX 安装脚本 ==="
echo

# 检查 Python 版本
echo "检查 Python 版本..."
python3 --version
if [ $? -ne 0 ]; then
    echo "错误：未找到 Python 3。请先安装 Python 3.6 或更高版本。"
    exit 1
fi

# 检查 Python 版本是否满足要求
PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
REQUIRED_VERSION="3.6"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" = "$REQUIRED_VERSION" ]; then
    echo "✓ Python 版本满足要求: $PYTHON_VERSION"
else
    echo "错误：Python 版本过低。需要 Python 3.6 或更高版本，当前版本: $PYTHON_VERSION"
    exit 1
fi

# 检查 tkinter（用于 GUI）
echo "检查 tkinter 支持..."
python3 -c "import tkinter" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓ tkinter 可用（支持 GUI 界面）"
else
    echo "⚠ tkinter 不可用（仅支持命令行界面）"
    echo "  要启用 GUI，请安装 tkinter："
    echo "  Ubuntu/Debian: sudo apt-get install python3-tk"
    echo "  CentOS/RHEL: sudo yum install tkinter"
    echo "  macOS: tkinter 通常随 Python 安装"
fi

# 检查 TeX 环境（用于 PDF 生成）
echo "检查 TeX 环境..."
which pdflatex >/dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✓ pdflatex 可用（支持 PDF 生成）"
else
    echo "⚠ pdflatex 不可用（无法生成 PDF 预览）"
    echo "  要启用 PDF 生成，请安装 TeX Live："
    echo "  Ubuntu/Debian: sudo apt-get install texlive-full"
    echo "  CentOS/RHEL: sudo yum install texlive"
    echo "  macOS: brew install texlive"
fi

# 设置可执行权限
echo "设置文件权限..."
chmod +x run.py
chmod +x md2latex.py
chmod +x md2latex_improved.py
chmod +x md2latex_cli.py
chmod +x md2latex_gui.py
chmod +x fix_math_errors.py

echo
echo "=== 安装完成 ==="
echo
echo "使用方法："
echo "1. 运行主程序：python3 run.py"
echo "2. 命令行转换：python3 md2latex_improved.py input.md"
echo "3. GUI 界面：python3 md2latex_gui.py"
echo
echo "更多信息请参阅 README.md"