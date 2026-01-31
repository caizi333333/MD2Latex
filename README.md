# MD2Latex

Markdown to LaTeX converter with automatic math formula error fixing.

## Features

- Convert Markdown to complete LaTeX documents
- Auto-fix common math formula errors (sum/prod subscripts, nested braces, etc.)
- CJK (Chinese) text support
- Code blocks with syntax highlighting
- Tables, lists, blockquotes, images, links
- Batch conversion of entire directories
- Clean CLI interface

## Installation

```bash
pip install -e .
```

## Usage

### Command Line

```bash
# Convert a single file
md2latex input.md -o output.tex

# Convert with default output name (input.tex)
md2latex input.md

# Batch convert a directory
md2latex ./docs/ --batch

# Disable math auto-fix
md2latex input.md --no-fix-math

# Output body only (no preamble)
md2latex input.md --body-only

# Disable CJK support
md2latex input.md --no-cjk
```

### Python API

```python
from md2latex import MarkdownToLatexConverter

converter = MarkdownToLatexConverter()

# Full document
latex = converter.convert("# Hello\n\nThis is **bold** text.")

# Body only
body = converter.convert_body("# Hello\n\nThis is **bold** text.")
```

### Math Formula Fixer

```python
from md2latex import MathFixer

fixer = MathFixer()
fixed = fixer.fix(r"\sum{i=1}^{n} x_i")
# Result: \sum_{i=1}^{n} x_i
```

## Math Fixes

The converter automatically fixes these common issues:

| Issue | Before | After |
|-------|--------|-------|
| Sum subscript | `\sum{i=1}^{n}` | `\sum_{i=1}^{n}` |
| Product subscript | `\prod{i=1}^{n}` | `\prod_{i=1}^{n}` |
| Limit subscript | `\lim{x \to 0}` | `\lim_{x \to 0}` |
| Nested braces | `\textit{{text}}` | `\text{text}` |
| Text in math | `$\textit{where}$` | `$\text{where}$` |
| Double superscript | `x^a^b` | `x^{a^{b}}` |
| Empty groups | `x_{}` | `x` |

## Testing

```bash
python -m pytest tests/ -v
```

## License

MIT
