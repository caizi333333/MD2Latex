import re
import os
import argparse

class MD2LaTeX:
    def __init__(self):
        self.placeholders = {}
        self.patterns = {
            'code_block': re.compile(r'```(\w*)\n([\s\S]*?)```'),
            'math_display': re.compile(r'\$\$\n([\s\S]*?)\n\$\$'),
            'math_inline': re.compile(r'\$(.+?)\$'),
            'header': re.compile(r'^(#{1,6})\s+(.*?)\s*#*$', re.MULTILINE),
            'unordered_list': re.compile(r'^\s*[*+-]\s+(.*?)$', re.MULTILINE),
            'ordered_list': re.compile(r'^\s*\d+\.\s+(.*?)$', re.MULTILINE),
            'blockquote': re.compile(r'^>\s+(.*?)$', re.MULTILINE),
            'horizontal_rule': re.compile(r'^\s*[-*_]{3,}\s*$', re.MULTILINE),
            'image': re.compile(r'!\[(.*?)\]\((.*?)\)'),
            'link': re.compile(r'(?<!\!)\[(.*?)\]\((.*?)\)'),
            'bold': re.compile(r'\*\*(.+?)\*\*|__(.+?)__'),
            'italic': re.compile(r'\*(.+?)\*|_(.+?)_'),
            'inline_code': re.compile(r'`([^`]+)`'),
        }

    def convert(self, md_text):
        self.placeholders.clear()
        
        md_text = self.patterns['code_block'].sub(self._extract('code_block'), md_text)
        md_text = self.patterns['math_display'].sub(self._extract('math_display'), md_text)
        md_text = self.patterns['math_inline'].sub(self._extract('math_inline'), md_text)
        md_text = self.patterns['inline_code'].sub(self._escape_inline_code, md_text)
        md_text = self.patterns['header'].sub(self._header_replace, md_text)
        md_text = self.patterns['bold'].sub(r'\\textbf{\1\2}', md_text)
        md_text = self.patterns['italic'].sub(r'\\textit{\1\2}', md_text)
        md_text = self.patterns['image'].sub(r'\\includegraphics{\2}', md_text)
        md_text = self.patterns['link'].sub(r'\\href{\2}{\1}', md_text)
        md_text = self.patterns['horizontal_rule'].sub(r'\\hrulefill', md_text)
        
        md_text = re.sub(r'(?:^\s*[*+-]\s+.*\n?)+', self._unordered_list_replace, md_text, flags=re.MULTILINE)
        md_text = re.sub(r'(?:^\s*\d+\.\s+.*\n?)+', self._ordered_list_replace, md_text, flags=re.MULTILINE)
        md_text = re.sub(r'(?:^>\s+.*\n?)+', self._blockquote_replace, md_text, flags=re.MULTILINE)

        for key, value in self.placeholders.items():
            if key.startswith('__CODE_BLOCK'):
                value = self.patterns['code_block'].sub(r'\\begin{verbatim}\n\2\n\\end{verbatim}', value)
            elif key.startswith('__MATH_DISPLAY'):
                value = self.patterns['math_display'].sub(r'\\[\n\1\n\\]', value)
            elif key.startswith('__MATH_INLINE'):
                value = self.patterns['math_inline'].sub(r'$\1$', value)
            md_text = md_text.replace(key, value)
            
        return md_text

    def _extract(self, name):
        def repl(match):
            key = f"__{name.upper()}_{len(self.placeholders)}__"
            self.placeholders[key] = match.group(0)
            return key
        return repl

    def _escape_inline_code(self, match):
        code = match.group(1)
        code = self._escape_latex(code)
        return f"\\texttt{{{code}}}"

    def _header_replace(self, match):
        level = len(match.group(1))
        text = match.group(2)
        sections = ['section', 'subsection', 'subsubsection', 'paragraph', 'subparagraph']
        sec_level = min(level - 1, len(sections) - 1)
        return f"\\{sections[sec_level]}{{{text}}}"

    def _unordered_list_replace(self, match):
        items = self.patterns['unordered_list'].findall(match.group(0))
        return "\\begin{itemize}\n" + "".join(f"  \\item {item}\n" for item in items) + "\\end{itemize}"

    def _ordered_list_replace(self, match):
        items = self.patterns['ordered_list'].findall(match.group(0))
        return "\\begin{enumerate}\n" + "".join(f"  \\item {item}\n" for item in items) + "\\end{enumerate}"

    def _blockquote_replace(self, match):
        items = self.patterns['blockquote'].findall(match.group(0))
        return "\\begin{quote}\n" + "".join(f"  {item}\n" for item in items) + "\\end{quote}"

    def _escape_latex(self, text):
        return text.replace('\\', '\\textbackslash{}').replace('{', '\\{').replace('}', '\\}').replace('_', '\\_').replace('^', '\\textasciicircum{}').replace('~', '\\textasciitilde{}').replace('&', '\\&').replace('%', '\\%').replace('$', '\\$').replace('#', '\\#')

    def convert_file(self, input_file, output_file=None):
        if not os.path.exists(input_file):
            print(f"错误：输入文件 '{input_file}' 不存在")
            return False
            
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
                
            latex_content = self.convert(md_content)
            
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