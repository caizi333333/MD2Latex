# MD2LaTeX

Markdown到LaTeX的转换工具，支持数学公式修复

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

### 方法一：直接使用

无需安装，只需下载源代码并确保系统中已安装Python 3.x。

```bash
# 克隆仓库
git clone https://github.com/username/md2latex.git
cd md2latex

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

### 在Python代码中使用

```python
# 使用标准版
from md2latex import MD2LaTeX
converter = MD2LaTeX()

# 或使用改进版（推荐）
from md2latex_improved import MD2LaTeXImproved
converter = MD2LaTeXImproved()

# 转换文件
converter.convert_file('input.md', 'output.tex')

# 或者直接转换文本
md_text = "# 标题\n这是**粗体**和*斜体*文本。"
latex_text = converter.convert(md_text)
print(latex_text)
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

## Overleaf集成

将生成的LaTeX文件导入Overleaf时，建议：

1. 使用改进版MD2LaTeX或修复工具处理文件
2. 确保添加必要的宏包：`amsmath`, `amssymb`, `mathtools`
3. 选择合适的编译器（XeLaTeX或LuaLaTeX）

详细指南请参考 [Overleaf集成指南](OVERLEAF_GUIDE.md)。

## 项目结构

```
.
├── md2latex.py            # 基本转换器
├── md2latex_improved.py   # 改进版转换器（推荐）
├── md2latex_cli.py        # 命令行界面
├── md2latex_gui.py        # 图形用户界面
├── fix_math_errors.py     # 数学公式修复工具
├── run.py                 # 主程序入口
├── OVERLEAF_GUIDE.md      # Overleaf集成指南
└── README.md              # 本文档
```

## 许可证

本项目采用MIT许可证。详情请参阅[LICENSE](LICENSE)文件。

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

### 代码示例

```python
def hello_world():
    print("Hello, World!")
```

### 列表

无序列表：
- 项目1
- 项目2
- 项目3

有序列表：
1. 第一步
2. 第二步
3. 第三步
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

\subsubsection{代码示例}

\begin{verbatim}
def hello_world():
    print("Hello, World!")
\end{verbatim}

\subsubsection{列表}

无序列表：
\begin{itemize}
\item 项目1
\item 项目2
\item 项目3
\end{itemize}

有序列表：
\begin{enumerate}
\item 第一步
\item 第二步
\item 第三步
\end{enumerate}

\end{CJK}
\end{document}
```

## 贡献指南

欢迎对本项目做出贡献！您可以通过以下方式参与：

1. 报告问题或提出建议
2. 提交代码改进
3. 完善文档
4. 添加新功能

请确保您的代码符合项目的编码风格，并包含适当的测试和文档。




## 注意事项

1. **中文支持**：默认使用CJKutf8包支持中文，如果需要其他语言支持，可能需要修改生成的LaTeX文件。

2. **数学公式**：虽然工具会尝试修复常见的数学公式错误，但复杂的数学公式可能仍需手动调整。

3. **图片路径**：转换后的LaTeX文件中，图片路径保持不变，可能需要根据实际情况调整。

4. **PDF生成**：生成PDF预览需要安装TeX环境（如TeX Live、MiKTeX等）。

## 常见问题解答

### Q: 为什么我的数学公式在Overleaf中显示错误？

**A**: 请尝试使用改进版转换器（`md2latex_improved.py`）或修复工具（`fix_math_errors.py`）。详细问题请参考[Overleaf集成指南](OVERLEAF_GUIDE.md)。

### Q: 如何处理复杂的表格？

**A**: 当前版本对复杂表格的支持有限，可能需要手动调整生成的LaTeX代码。

### Q: 如何自定义LaTeX文档类和宏包？

**A**: 目前需要在转换后手动修改生成的LaTeX文件。未来版本可能会添加自定义模板功能。

### Q: 批量转换时如何保持目录结构？

**A**: 使用命令行界面的批量模式（`-b`参数）或GUI中的批量转换功能，它们会自动保持相对目录结构。



## 许可证

MIT
