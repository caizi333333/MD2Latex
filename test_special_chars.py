#!/usr/bin/env python3

import sys
sys.path.append('.')
from md2latex import MD2LaTeX

# 创建一个包含特殊字符的代码块测试
md_content = """# 特殊字符测试

## 代码块中的特殊字符

```python
def special_chars():
    # LaTeX特殊字符: # $ % & ~ _ ^ \ { }
    print('特殊字符: # $ % & ~ _ ^ \\ { }')
    latex_command = '\\textbf{粗体文本}'
    math = '$E = mc^2$'
    return f"结果: {latex_command} 和 {math}"
```

## 行内代码中的特殊字符

行内代码 `print('特殊字符: # $ % & ~ _ ^ \\ { }')` 测试。

## 数学公式中的特殊字符

行内公式: $\\alpha + \\beta = \\gamma$

行间公式:

$$\\sum_{i=1}^{n} i = \\frac{n(n+1)}{2}$$
"""

# 初始化转换器
converter = MD2LaTeX()

# 转换Markdown到LaTeX
latex_content = converter.convert(md_content)

# 打印结果
print("=== Markdown 输入 ===")
print(md_content)
print("\n=== LaTeX 输出 ===")
print(latex_content)

# 检查特殊字符是否正确处理
print("\n=== 检查结果 ===")

# 检查代码块中的特殊字符
if '\\begin{verbatim}\ndef special_chars():' in latex_content and '# LaTeX特殊字符: # $ % & ~ _ ^ \\ { }' in latex_content:
    print("✓ 代码块中的特殊字符处理正确")
else:
    print("✗ 代码块中的特殊字符处理错误")

# 检查行内代码中的特殊字符
if '\\texttt{print(\'特殊字符: \\textbackslash{}# \\textbackslash{}$ \\textbackslash{}% \\textbackslash{}& \\textbackslash{}textasciitilde{} \\textbackslash{}_ \\textbackslash{}textasciicircum{} \\textbackslash{} \\textbackslash{}{ \\textbackslash{}}\')}' in latex_content:
    print("✓ 行内代码中的特殊字符处理正确")
else:
    print("✗ 行内代码中的特殊字符处理错误")
    # 打印实际输出，帮助调试
    import re
    match = re.search(r'\\texttt{print\(\'特殊字符:.*?\)\)}', latex_content)
    if match:
        print(f"实际输出: {match.group(0)}")
    else:
        print("无法找到行内代码输出")

# 检查数学公式中的特殊字符
if '$\\alpha + \\beta = \\gamma$' in latex_content:
    print("✓ 行内数学公式中的特殊字符处理正确")
else:
    print("✗ 行内数学公式中的特殊字符处理错误")

if '$$\\sum_{i=1}^{n} i = \\frac{n(n+1)}{2}$$' in latex_content:
    print("✓ 行间数学公式中的特殊字符处理正确")
else:
    print("✗ 行间数学公式中的特殊字符处理错误")