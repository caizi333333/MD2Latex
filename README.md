# MD2LaTeX

Markdown到LaTeX的转换工具，支持数学公式修复

## 功能特点

- 支持基本的Markdown语法转换为对应的LaTeX格式
- 支持数学公式（行内和行间公式）
- 支持代码块和行内代码
- 支持粗体、斜体等文本格式
- 支持图片和链接
- 支持标题（多级标题）
- 支持无序列表和有序列表
- 支持引用块
- 支持水平分隔线
- 自动生成完整的LaTeX文档结构
- 支持中文（使用CJKutf8包）

## 安装

无需安装，只需确保系统中已安装Python 3.x。

## 使用方法

### 命令行使用

```bash
python md2latex.py input.md [-o output.tex]
```

参数说明：
- `input.md`：输入的Markdown文件路径
- `-o, --output`：（可选）输出的LaTeX文件路径，如果不指定，将使用输入文件名并更改扩展名为.tex

### 在Python代码中使用

```python
from md2latex import MD2LaTeX

converter = MD2LaTeX()

# 转换文件
converter.convert_file('input.md', 'output.tex')

# 或者直接转换文本
md_text = "# 标题\n这是**粗体**和*斜体*文本。"
latex_text = converter.convert(md_text)
print(latex_text)
```

## 示例

### 输入 (Markdown)

```markdown
# 标题

这是一段包含**粗体**和*斜体*的文本。

## 子标题

- 列表项1
- 列表项2
- 列表项3

### 数学公式

行内公式：$E=mc^2$

行间公式：

$$
\int_{a}^{b} f(x) \, dx = F(b) - F(a)
$$

### 代码

```python
def hello_world():
    print("Hello, World!")
```

> 这是一段引用文本
```

### 输出 (LaTeX)

```latex
\documentclass{article}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{CJKutf8}
\begin{document}
\begin{CJK}{UTF8}{gbsn}

\section{标题}

这是一段包含\textbf{粗体}和\textit{斜体}的文本。

\subsection{子标题}

\begin{itemize}
  \item 列表项1
  \item 列表项2
  \item 列表项3
\end{itemize}

\subsubsection{数学公式}

行内公式：$E=mc^2$

行间公式：

\[
\int_{a}^{b} f(x) \, dx = F(b) - F(a)
\]

\subsubsection{代码}

\begin{verbatim}
def hello_world():
    print("Hello, World!")
\end{verbatim}

\begin{quote}
  这是一段引用文本
\end{quote}

\end{CJK}
\end{document}
```

## 注意事项

1. 生成的LaTeX文件需要使用支持CJKutf8包的LaTeX编译器（如XeLaTeX或pdfLaTeX）进行编译。
2. 对于复杂的Markdown文档，可能需要手动调整生成的LaTeX文件。
3. 图片路径需要确保在LaTeX编译环境中可访问。

## 许可证

MIT
