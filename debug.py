#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
调试MD2LaTeX转换器
"""

from md2latex import MD2LaTeX

def debug_conversion():
    converter = MD2LaTeX()
    
    # 测试代码块转换
    md_code = "```python\ndef hello():\n    print('Hello')\n```"
    print("\n测试代码块转换:")
    print("输入:", md_code)
    result = converter.convert(md_code)
    print("输出:", result)
    
    # 测试数学公式转换
    md_math = "$E=mc^2$"
    print("\n测试数学公式转换:")
    print("输入:", md_math)
    result = converter.convert(md_math)
    print("输出:", result)
    
    # 测试行间数学公式
    md_math_block = "$$\\int_{a}^{b} f(x) \\, dx$$"
    print("\n测试行间数学公式转换:")
    print("输入:", md_math_block)
    result = converter.convert(md_math_block)
    print("输出:", result)

if __name__ == "__main__":
    debug_conversion()