#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MD2LaTeX: 一个将Markdown转换为LaTeX的工具

这个脚本可以将Markdown格式的文件转换为LaTeX格式，支持常见的Markdown语法元素。
"""

import argparse
import re
import os
import sys


class MD2LaTeX:
    def __init__(self):
        self.math_pattern = re.compile(r'\$(.+?)\$|\$\$(.+?)\$\$')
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
        # 直接处理数学表达式和代码块，不使用占位符
        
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
        
        # 处理数学表达式
        def math_replace(match):
            inline_math = match.group(1)
            display_math = match.group(2)
            
            if inline_math:
                return f"${inline_math}$"
            else:
                return f"\\[\n{display_math}\n\\]"
        
        # 替换数学表达式
        md_text = self.math_pattern.sub(math_replace, md_text)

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

        # 行内代码已在前面处理过，这里不再重复处理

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

        # 不再需要恢复占位符，因为我们直接处理了数学表达式和代码块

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
    parser = argparse.ArgumentParser(description='将Markdown文件转换为LaTeX格式')
    parser.add_argument('input', help='输入的Markdown文件路径')
    parser.add_argument('-o', '--output', help='输出的LaTeX文件路径（可选）')
    
    args = parser.parse_args()
    
    converter = MD2LaTeX()
    converter.convert_file(args.input, args.output)


if __name__ == "__main__":
    main()