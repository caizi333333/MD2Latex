@echo off
chcp 65001 >nul

REM MD2LaTeX 安装脚本
REM 适用于 Windows 系统

echo === MD2LaTeX 安装脚本 ===
echo.

REM 检查 Python 版本
echo 检查 Python 版本...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到 Python。请先安装 Python 3.6 或更高版本。
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Python 版本: %PYTHON_VERSION%

REM 检查 tkinter（用于 GUI）
echo 检查 tkinter 支持...
python -c "import tkinter" >nul 2>&1
if errorlevel 1 (
    echo ⚠ tkinter 不可用（仅支持命令行界面）
    echo   请重新安装 Python 并确保包含 tkinter
) else (
    echo ✓ tkinter 可用（支持 GUI 界面）
)

REM 检查 TeX 环境（用于 PDF 生成）
echo 检查 TeX 环境...
where pdflatex >nul 2>&1
if errorlevel 1 (
    echo ⚠ pdflatex 不可用（无法生成 PDF 预览）
    echo   要启用 PDF 生成，请安装 MiKTeX 或 TeX Live：
    echo   MiKTeX: https://miktex.org/download
    echo   TeX Live: https://tug.org/texlive/
) else (
    echo ✓ pdflatex 可用（支持 PDF 生成）
)

echo.
echo === 安装完成 ===
echo.
echo 使用方法：
echo 1. 运行主程序：python run.py
echo 2. 命令行转换：python md2latex_improved.py input.md
echo 3. GUI 界面：python md2latex_gui.py
echo.
echo 更多信息请参阅 README.md
echo.
pause