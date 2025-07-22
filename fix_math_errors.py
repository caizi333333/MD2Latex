#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
LaTeX数学公式错误修复工具

这个脚本可以修复MD2LaTeX转换后常见的LaTeX数学公式错误，
特别是在Overleaf中可能出现的"Missing $ inserted"错误。
"""

import argparse
import re
import os
import sys


def fix_math_errors(tex_content):
    """
    修复LaTeX文件中的数学公式错误
    """
    # 提取所有数学环境（行内和行间）
    math_pattern = re.compile(r'\$(.*?)\$|\$\$(.*?)\$\$|\\begin\{(equation|align|gather|multline|cases)\}(.*?)\\end\{\3\}', re.DOTALL)
    
    def fix_math(match):
        inline_math = match.group(1)
        display_math = match.group(2)
        env_type = match.group(3)
        env_content = match.group(4)
        
        if inline_math:
            fixed_math = fix_math_content(inline_math)
            return f"${fixed_math}$"
        elif display_math:
            fixed_math = fix_math_content(display_math)
            return f"$$\n{fixed_math}\n$$"
        elif env_type and env_content:
            fixed_content = fix_math_content(env_content)
            return f"\\begin{{{env_type}}}{fixed_content}\\end{{{env_type}}}"
        else:
            return match.group(0)
    
    # 只在数学环境中应用修复
    tex_content = math_pattern.sub(fix_math, tex_content)
    
    # 特殊处理一些复杂情况
    # 处理嵌套结构中的特殊情况
    tex_content = re.sub(r'\\mathbb\{E\}\\left\[ \\frac\{1\}\{n\} \\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([^{}]*)\}([a-zA-Z]) \\right\]', 
                       r'\\mathbb{E}\\left[ \\frac{1}{n} \\sum_{\1}^{\2} \3_{\4} \\right]', tex_content)
    
    # 处理 L\textit{{BC} = \frac{1}{N} \sum}{i=1}^{N} 这种特殊情况
    tex_content = re.sub(r'L\\textit\{\{BC\}\s*=\s*\\frac\{1\}\{N\}\s*\\sum\}\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'L_{BC} = \\frac{1}{N} \\sum_{\1}^{\2}', tex_content)
    
    # 处理多重上下标的公式
    tex_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*\\sum\}\{([^{}]+)\}\^\{([^{}]+)\}\s*a\\textit\{\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2} \\sum_{\3}^{\4} a_{\5}', tex_content)
    
    # 处理公式后半部分
    tex_content = re.sub(r'\\sum\}\{([^{}]+)\}\^\{([^{}]+)\}\s*\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*a\}\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2} \\sum_{\3}^{\4} a_{\5}', tex_content)
    
    return tex_content


def fix_math_content(math_content):
    """
    修复数学公式内容中的常见问题
    """
    # 1. 修复嵌套大括号问题，如 \textit{{text}} -> \text{text}
    math_content = re.sub(r'\\textit\{\{([^{}]*)\}\}', r'\\text{\1}', math_content)
    
    # 2. 将数学环境中的 \textit 替换为 \text
    math_content = re.sub(r'\\textit\{([^{}]+)\}', r'\\text{\1}', math_content)
    
    # 3. 修复下标问题，如 x\textit{i = y} -> x_{i = y}
    math_content = re.sub(r'([a-zA-Z])\\textit\{([^{}]+)\}', r'\1_{\2}', math_content)
    
    # 3.1 修复特殊下标问题，如 x\textit{i = y}i^2 -> x_{i = y i^2}
    math_content = re.sub(r'([a-zA-Z])\\text\{([^{}]+)\}([a-zA-Z0-9\\^]+)', r'\1_{\2 \3}', math_content)
    
    # 4. 修复简单的下标问题，如 x_i^2 -> x_{i}^{2}
    math_content = re.sub(r'([a-zA-Z])_([a-zA-Z0-9])([\\^]?)', r'\1_{\2}\3', math_content)
    
    # 4. 修复花括号下标问题，如 a{i,j} -> a_{i,j}
    # 只匹配单个字母后面跟着花括号的情况，避免匹配LaTeX命令
    math_content = re.sub(r'(?<!\\)([a-zA-Z])\{([^{}]+)\}', r'\1_{\2}', math_content)
    
    # 4.1 特别处理嵌套结构中的特殊情况
    # 修复 \mathbb{E}\left[ \frac{1}{n} \sum\textit{{i=1}^{n} X}i \right] = \mu
    math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([^{}]*)\}([a-zA-Z])', 
                       r'\\sum_{\1}^{\2} \3_{\4}', math_content)
    
    # 5. 修复求和符号的上下限位置问题
    # 5.1 修复 \sum\textit{{i=1}^{n} X} -> \sum_{i=1}^{n} X
    math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([^{}]*)\}', 
                       r'\\sum_{\1}^{\2} \3', math_content)
    
    # 5.2 修复 \sum{i=1}^{n} -> \sum_{i=1}^{n}
    math_content = re.sub(r'\\sum\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2}', math_content)
    
    # 5.3 修复 \sum\textit{{i=1}^{n} X}i -> \sum_{i=1}^{n} X_i
    math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([^{}]*)\}([a-zA-Z])', 
                       r'\\sum_{\1}^{\2} \3_{\4}', math_content)
    
    # 6. 修复特殊情况：L\textit{{BC} = \frac{1}{N} \sum}{i=1}^{N}
    # 6.1 先处理 L\textit{{BC} = ...} -> L_{BC} = ...
    math_content = re.sub(r'([a-zA-Z])\\textit\{\{([^{}]+)\}\s*=\s*([^{}]*)\}', 
                       r'\1_{\2} = \3', math_content)
    
    # 6.1.1 处理 L\textit{{BC} 这种没有等号的情况
    math_content = re.sub(r'([a-zA-Z])\\textit\{\{([^{}]+)\}', 
                       r'\1_{\2}', math_content)
    
    # 6.2 处理 L_{BC} = \frac{1}{N} \sum}{i=1}^{N} -> L_{BC} = \frac{1}{N} \sum_{i=1}^{N}
    math_content = re.sub(r'(\\sum)\}\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'\1_{\2}^{\3}', math_content)
    
    # 7. 修复多重上下标问题
    # 7.1 修复 a\textit{{i,j} = \sum}{j=1}^{m} -> a_{i,j} = \sum_{j=1}^{m}
    math_content = re.sub(r'([a-zA-Z])\\textit\{\{([^{}]+)\}\s*=\s*([^{}]*)\}', 
                       r'\1_{\2} = \3', math_content)
    
    # 7.2 修复 \sum\textit{{i=1}^{n} \sum}{j=1}^{m} -> \sum_{i=1}^{n} \sum_{j=1}^{m}
    math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*\\sum\}\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2} \\sum_{\3}^{\4}', math_content)
    
    # 7.3 修复 \sum{j=1}^{m} \sum{i=1}^{n} -> \sum_{j=1}^{m} \sum_{i=1}^{n}
    math_content = re.sub(r'\\sum\{([^{}]+)\}\^\{([^{}]+)\}\s*\\sum\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2} \\sum_{\3}^{\4}', math_content)
    
    # 7.4 修复单个 \sum{i=1}^{n} -> \sum_{i=1}^{n}
    math_content = re.sub(r'\\sum\{([^{}]+)\}\^\{([^{}]+)\}', 
                       r'\\sum_{\1}^{\2}', math_content)
    
    # 8. 修复嵌套结构问题
    # 8.1 修复 \mathbb{E}\left[ \frac{1}{n} \sum\textit{{i=1}^{n} X}i \right]
    math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([a-zA-Z])\}([a-zA-Z])', 
                       r'\\sum_{\1}^{\2} \3_{\4}', math_content)
    
    # 9. 确保左右括号匹配
    # 计算数学公式中左右括号的数量
    left_count = math_content.count('\\left')
    right_count = math_content.count('\\right')
    
    # 如果左括号多于右括号，在公式末尾添加缺少的右括号
    if left_count > right_count:
        diff = left_count - right_count
        math_content += '\\right)' * diff
    
    return math_content


def main():
    parser = argparse.ArgumentParser(description='修复LaTeX文件中的数学公式错误')
    parser.add_argument('input', help='输入的LaTeX文件路径')
    parser.add_argument('-o', '--output', help='输出的修复后LaTeX文件路径（可选）')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"错误：输入文件 '{args.input}' 不存在")
        return 1
        
    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            tex_content = f.read()
            
        fixed_content = fix_math_errors(tex_content)
        
        if args.output:
            output_file = args.output
        else:
            base_name, ext = os.path.splitext(args.input)
            output_file = f"{base_name}_fixed{ext}"
            
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
            
        print(f"修复成功：'{args.input}' -> '{output_file}'")
        return 0
        
    except Exception as e:
        print(f"修复过程中出错：{str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())