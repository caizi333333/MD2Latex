# MD2LaTeX

<div align="center">

![MD2LaTeX Logo](https://via.placeholder.com/200x200?text=MD2LaTeX)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)](https://www.python.org/downloads/)

**将Markdown文档转换为LaTeX格式，支持数学公式自动修复**

[English](README_EN.md) | 简体中文

</div>

## 功能特点

- 支持基本的Markdown语法转换为对应的LaTeX格式
- 支持数学公式（行内和行间公式）并自动修复常见错误
- 支持代码块和行内代码
- 支持粗体、斜体等文本格式
- 支持图片和链接
- 支持标题（多级标题）
- 支持无序列表和有序列表
- 支持引用块
- 支持水平分隔线
- 自动生成完整的LaTeX文档结构
- 支持中文（使用CJKutf8包）
- 提供命令行界面和图形用户界面
- 支持批量转换
- 支持生成PDF预览（需安装TeX环境）

## 安装

### 基本要求

- Python 3.6+
- 可选：TeX环境（用于生成PDF预览）

### 方法一：克隆仓库

```bash
# 克隆仓库
git clone https://github.com/username/md2latex.git
cd md2latex

# 安装（Linux/macOS）
chmod +x install.sh
./install.sh

# 安装（Windows）
install.bat

# 运行程序
python run.py
```

### 方法二：使用pip安装

```bash
pip install md2latex
```

## 使用方法

### 快速启动

运行主程序，选择GUI或CLI模式：

```bash
python run.py
```

### 命令行使用

#### 基本转换

```bash
python md2latex.py input.md [-o output.tex]
```

#### 使用改进版（推荐）

```bash
python md2latex_improved.py input.md [-o output.tex]
```

#### 高级命令行界面

```bash
python md2latex_cli.py input.md [-o output.tex] [-b] [-p]
```

参数说明：
- `input.md`：输入的Markdown文件路径
- `-o, --output`：（可选）输出的LaTeX文件路径
- `-b, --batch`：（可选）批量转换模式
- `-p, --preview`：（可选）转换后生成PDF预览

### 图形界面使用

```bash
python md2latex_gui.py
```

## 数学公式修复

本工具特别关注数学公式在Markdown转LaTeX过程中的常见问题，提供了多种解决方案：

### 自动修复（推荐）

使用改进版转换器自动修复常见的数学公式问题：

```bash
python md2latex_improved.py your_markdown.md -o your_output.tex
```

### 后处理修复

对已转换的LaTeX文件进行修复：

```bash
python fix_math_errors.py your_latex.tex -o your_fixed.tex
```

### 常见问题修复

- 嵌套大括号问题（`\textit{{text}}` → `\text{text}`）
- 求和符号上下限问题（`\sum {i=1}^{N}` → `\sum_{i=1}^{N}`）
- 数学环境中文本格式问题
- 左右括号不匹配问题

更多详细信息，请参考 [Overleaf集成指南](OVERLEAF_GUIDE.md)。

## 示例

### 输入（Markdown）

```markdown
# 文档标题

## 第一部分

这是一段包含**粗体**和*斜体*的文本。

### 数学公式

行内公式：$E=mc^2$

行间公式：
$$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$
```

### 输出（LaTeX）

```latex
\documentclass{article}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{mathtools}
\usepackage{CJKutf8}

\begin{document}
\begin{CJK}{UTF8}{gbsn}

\section{文档标题}

\subsection{第一部分}

这是一段包含\textbf{粗体}和\textit{斜体}的文本。

\subsubsection{数学公式}

行内公式：$E=mc^2$

行间公式：
\[
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
\]

\end{CJK}
\end{document}
```

## 贡献

欢迎贡献代码！请参阅[贡献指南](CONTRIBUTING.md)了解详情。

## 许可证

本项目采用MIT许可证。详情请参阅[LICENSE](LICENSE)文件。