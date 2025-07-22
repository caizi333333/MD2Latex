# MD2LaTeX

<div align="center">

![MD2LaTeX Logo](https://via.placeholder.com/200x200?text=MD2LaTeX)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)](https://www.python.org/downloads/)

**Convert Markdown documents to LaTeX format with automatic math formula fixes**

English | [简体中文](README_GITHUB.md)

</div>

## Features

- Converts basic Markdown syntax to corresponding LaTeX format
- Supports math formulas (inline and display) with automatic error fixing
- Supports code blocks and inline code
- Supports bold, italic, and other text formatting
- Supports images and links
- Supports headings (multiple levels)
- Supports unordered and ordered lists
- Supports blockquotes
- Supports horizontal rules
- Automatically generates complete LaTeX document structure
- Supports Chinese text (using CJKutf8 package)
- Provides both command-line interface and graphical user interface
- Supports batch conversion
- Supports PDF preview generation (requires TeX environment)

## Installation

### Requirements

- Python 3.6+
- Optional: TeX environment (for PDF preview generation)

### Method 1: Clone Repository

```bash
# Clone repository
git clone https://github.com/username/md2latex.git
cd md2latex

# Install (Linux/macOS)
chmod +x install.sh
./install.sh

# Install (Windows)
install.bat

# Run the program
python run.py
```

### Method 2: Install via pip

```bash
pip install md2latex
```

## Usage

### Quick Start

Run the main program and choose between GUI or CLI mode:

```bash
python run.py
```

### Command Line Usage

#### Basic Conversion

```bash
python md2latex.py input.md [-o output.tex]
```

#### Using Improved Version (Recommended)

```bash
python md2latex_improved.py input.md [-o output.tex]
```

#### Advanced Command Line Interface

```bash
python md2latex_cli.py input.md [-o output.tex] [-b] [-p]
```

Parameters:
- `input.md`: Path to the input Markdown file
- `-o, --output`: (Optional) Path to the output LaTeX file
- `-b, --batch`: (Optional) Batch conversion mode
- `-p, --preview`: (Optional) Generate PDF preview after conversion

### Graphical Interface Usage

```bash
python md2latex_gui.py
```

## Math Formula Fixes

This tool specifically addresses common issues with math formulas when converting from Markdown to LaTeX, providing multiple solutions:

### Automatic Fixes (Recommended)

Use the improved converter to automatically fix common math formula issues:

```bash
python md2latex_improved.py your_markdown.md -o your_output.tex
```

### Post-processing Fixes

Apply fixes to already converted LaTeX files:

```bash
python fix_math_errors.py your_latex.tex -o your_fixed.tex
```

### Common Issues Fixed

- Nested braces problem (`\textit{{text}}` → `\text{text}`)
- Summation subscript/superscript issues (`\sum {i=1}^{N}` → `\sum_{i=1}^{N}`)
- Text formatting issues in math environments
- Mismatched parentheses problems

For more detailed information, please refer to the [Overleaf Integration Guide](OVERLEAF_GUIDE.md).

## Example

### Input (Markdown)

```markdown
# Document Title

## First Section

This is a paragraph with **bold** and *italic* text.

### Math Formulas

Inline formula: $E=mc^2$

Display formula:
$$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$
```

### Output (LaTeX)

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

\section{Document Title}

\subsection{First Section}

This is a paragraph with \textbf{bold} and \textit{italic} text.

\subsubsection{Math Formulas}

Inline formula: $E=mc^2$

Display formula:
\[
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
\]

\end{CJK}
\end{document}
```

## Contributing

Contributions are welcome! Please see the [Contributing Guide](CONTRIBUTING.md) for details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.