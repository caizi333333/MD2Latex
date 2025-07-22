#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MD2LaTeX改进版: 一个将Markdown转换为LaTeX的工具

这个脚本可以将Markdown格式的文件转换为LaTeX格式，支持常见的Markdown语法元素。
改进了数学公式的处理，避免在Overleaf中出现常见错误。
"""

import argparse
import re
import os
import sys


class MD2LaTeXImproved:
    def __init__(self):
        self.math_pattern = re.compile(r'\$(.+?)\$|\$\$([\s\S]+?)\$\$', re.DOTALL)
        self.code_block_pattern = re.compile(r'```(\w*)\n([\s\S]*?)```')
        self.inline_code_pattern = re.compile(r'`([^`]+)`')
        self.bold_pattern = re.compile(r'\*\*(.+?)\*\*|__(.+?)__')
        self.italic_pattern = re.compile(r'\*(.+?)\*|_(.+?)_')
        self.image_pattern = re.compile(r'!\[(.*?)\]\((.*?)\)')
        self.link_pattern = re.compile(r'(?<!!)\[(.*?)\]\((.*?)\)')
        self.header_pattern = re.compile(r'^(#{1,6})\s+(.*?)\s*#*$', re.MULTILINE)
        self.unordered_list_pattern = re.compile(r'^\s*[*+-]\s+(.*?)$', re.MULTILINE)
        self.ordered_list_pattern = re.compile(r'^\s*\d+\.\s+(.*?)$', re.MULTILINE)
        self.table_pattern = re.compile(r'^\|(.+)\|$', re.MULTILINE)
        self.blockquote_pattern = re.compile(r'^>\s+(.*?)$', re.MULTILINE)
        self.horizontal_rule_pattern = re.compile(r'^\s*[-*_]{3,}\s*$', re.MULTILINE)

    def convert(self, md_text):
        """
        将Markdown文本转换为LaTeX格式
        """
        # 处理代码块
        def code_block_replace(match):
            lang = match.group(1) or ""
            code = match.group(2)
            # 代码块中不需要转义，因为verbatim环境会原样显示
            return f"\\begin{{verbatim}}\n{code}\n\\end{{verbatim}}"
        
        # 替换代码块
        md_text = self.code_block_pattern.sub(code_block_replace, md_text)
        
        # 处理行内代码
        def inline_code_replace(match):
            code = match.group(1)
            # 转义LaTeX特殊字符
            code = self._escape_latex(code)
            return f"\\texttt{{{code}}}"
            
        md_text = self.inline_code_pattern.sub(inline_code_replace, md_text)
        
        # 预处理数学表达式，先提取出来，避免被其他替换规则影响
        math_blocks = []
        
        def extract_math(match):
            inline_math = match.group(1)
            display_math = match.group(2)
            
            if inline_math:
                # 修复行内数学公式
                fixed_math = self._fix_math_content(inline_math)
                math_blocks.append((True, fixed_math))
                return f"INLINE_MATH_PLACEHOLDER_{len(math_blocks)-1}"
            else:
                # 修复行间数学公式
                fixed_math = self._fix_math_content(display_math)
                math_blocks.append((False, fixed_math))
                return f"DISPLAY_MATH_PLACEHOLDER_{len(math_blocks)-1}"
        
        # 提取并修复数学表达式
        md_text = self.math_pattern.sub(extract_math, md_text)

        # 转换标题
        def header_replace(match):
            level = len(match.group(1))
            text = match.group(2)
            
            if level == 1:
                return f"\\section{{{text}}}"
            elif level == 2:
                return f"\\subsection{{{text}}}"
            elif level == 3:
                return f"\\subsubsection{{{text}}}"
            elif level == 4:
                return f"\\paragraph{{{text}}}"
            elif level == 5 or level == 6:
                return f"\\subparagraph{{{text}}}"

        md_text = self.header_pattern.sub(header_replace, md_text)

        # 转换粗体
        def bold_replace(match):
            text = match.group(1) or match.group(2)
            return f"\\textbf{{{text}}}"

        md_text = self.bold_pattern.sub(bold_replace, md_text)

        # 转换斜体
        def italic_replace(match):
            text = match.group(1) or match.group(2)
            return f"\\textit{{{text}}}"

        md_text = self.italic_pattern.sub(italic_replace, md_text)

        # 转换图片
        md_text = self.image_pattern.sub(r'\\includegraphics{\2}', md_text)

        # 转换链接
        md_text = self.link_pattern.sub(r'\\href{\2}{\1}', md_text)

        # 转换无序列表
        if self.unordered_list_pattern.search(md_text):
            # 找到所有无序列表项
            list_items = self.unordered_list_pattern.findall(md_text)
            if list_items:
                list_latex = "\\begin{itemize}"
                for item in list_items:
                    list_latex += f"\n  \\item {item}"
                list_latex += "\n\\end{itemize}"
                
                # 替换原文本中的列表
                md_text = self.unordered_list_pattern.sub("", md_text)
                md_text += "\n" + list_latex

        # 转换有序列表
        if self.ordered_list_pattern.search(md_text):
            # 找到所有有序列表项
            list_items = self.ordered_list_pattern.findall(md_text)
            if list_items:
                list_latex = "\\begin{enumerate}"
                for item in list_items:
                    list_latex += f"\n  \\item {item}"
                list_latex += "\n\\end{enumerate}"
                
                # 替换原文本中的列表
                md_text = self.ordered_list_pattern.sub("", md_text)
                md_text += "\n" + list_latex

        # 转换引用块
        if self.blockquote_pattern.search(md_text):
            # 找到所有引用块
            quotes = self.blockquote_pattern.findall(md_text)
            if quotes:
                quote_latex = "\\begin{quote}"
                for quote in quotes:
                    quote_latex += f"\n  {quote}"
                quote_latex += "\n\\end{quote}"
                
                # 替换原文本中的引用
                md_text = self.blockquote_pattern.sub("", md_text)
                md_text += "\n" + quote_latex

        # 转换水平线
        md_text = self.horizontal_rule_pattern.sub(r'\\hrulefill', md_text)
        
        # 恢复数学表达式
        for i, (is_inline, math_content) in enumerate(math_blocks):
            if is_inline:
                md_text = md_text.replace(f"INLINE_MATH_PLACEHOLDER_{i}", f"${math_content}$")
            else:
                md_text = md_text.replace(f"DISPLAY_MATH_PLACEHOLDER_{i}", f"$$\n{math_content}\n$$")

        return md_text

    def _escape_latex(self, text):
        """
        转义LaTeX特殊字符
        """
        # 转义特殊字符
        escape_chars = {
            '&': '\\&',
            '%': '\\%',
            '$': '\\$',
            '#': '\\#',
            '_': '\\_',
            '{': '\\{',
            '}': '\\}',
            '~': '\\textasciitilde{}',
            '^': '\\textasciicircum{}',
            '\\': '\\textbackslash{}',
        }
        
        for char, replacement in escape_chars.items():
            text = text.replace(char, replacement)
            
        return text

    def _fix_math_content(self, math_content):
        """
        修复数学公式内容中的常见问题
        """
        # 1. 修复嵌套大括号问题，如 \textit{{text}} -> \text{text}
        math_content = re.sub(r'\\textit\{\{([^{}]*)\}\}', r'\\text{\1}', math_content)
        
        # 2. 将数学环境中的 \textit 替换为 \text
        math_content = re.sub(r'\\textit\{([^{}]+)\}', r'\\text{\1}', math_content)
        
        # 3. 修复下标问题，如 x\textit{i = y} -> x_{i = y}
        math_content = re.sub(r'([a-zA-Z])\\textit\{([^{}]+)\}', r'\1_{\2}', math_content)
        
        # 4. 修复简单的下标问题，如 x_i^2 -> x_{i}^{2}
        math_content = re.sub(r'([a-zA-Z])_([a-zA-Z0-9])([\^]?)', r'\1_{\2}\3', math_content)
        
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
        
        # 8. 修复嵌套结构问题
        # 8.1 修复 \mathbb{E}\left[ \frac{1}{n} \sum\textit{{i=1}^{n} X}i \right]
        math_content = re.sub(r'\\sum\\textit\{\{([^{}]+)\}\^\{([^{}]+)\}\s*([a-zA-Z])\}([a-zA-Z])', 
                             r'\\sum_{\1}^{\2} \3_{\4}', math_content)
        
        # 9. 确保左右括号匹配
        left_count = math_content.count('\\left')
        right_count = math_content.count('\\right')
        
        if left_count > right_count:
            math_content += '\\right)' * (left_count - right_count)
        
        return math_content

    def convert_file(self, input_file, output_file=None):
        """
        转换Markdown文件为LaTeX文件
        """
        if not os.path.exists(input_file):
            print(f"错误：输入文件 '{input_file}' 不存在")
            return False
            
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
                
            latex_content = self.convert(md_content)
            
            # 添加LaTeX文档结构
            latex_document = (
                "\\documentclass{article}\n"
                "\\usepackage{graphicx}\n"
                "\\usepackage{hyperref}\n"
                "\\usepackage{amsmath}\n"
                "\\usepackage{amssymb}\n"
                "\\usepackage{mathtools}\n"  # 添加mathtools宏包以提供更多数学功能
                "\\usepackage{CJKutf8}\n"
                "\\begin{document}\n"
                "\\begin{CJK}{UTF8}{gbsn}\n\n"
                f"{latex_content}\n\n"
                "\\end{CJK}\n"
                "\\end{document}"
            )
            
            if output_file is None:
                base_name = os.path.splitext(input_file)[0]
                output_file = f"{base_name}.tex"
                
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(latex_document)
                
            print(f"转换成功：'{input_file}' -> '{output_file}'")
            return True
            
        except Exception as e:
            print(f"转换过程中出错：{str(e)}")
            return False


def main():
    parser = argparse.ArgumentParser(description='将Markdown文件转换为LaTeX格式（改进版）')
    parser.add_argument('input', help='输入的Markdown文件路径')
    parser.add_argument('-o', '--output', help='输出的LaTeX文件路径（可选）')
    
    args = parser.parse_args()
    
    converter = MD2LaTeXImproved()
    converter.convert_file(args.input, args.output)


if __name__ == "__main__":
    main()