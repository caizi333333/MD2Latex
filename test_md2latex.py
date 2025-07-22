#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试MD2LaTeX转换器
"""

import unittest
from md2latex import MD2LaTeX


class TestMD2LaTeX(unittest.TestCase):
    def setUp(self):
        self.converter = MD2LaTeX()

    def test_headers(self):
        md = "# 一级标题\n## 二级标题\n### 三级标题"
        expected = "\\section{一级标题}\n\\subsection{二级标题}\n\\subsubsection{三级标题}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_emphasis(self):
        md = "这是**粗体**和*斜体*文本"
        expected = "这是\\textbf{粗体}和\\textit{斜体}文本"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_inline_code(self):
        md = "这是`行内代码`示例"
        expected = "这是\\texttt{行内代码}示例"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_code_block(self):
        md = "```python\ndef hello():\n    print('Hello')\n```"
        result = self.converter.convert(md).strip()
        self.assertTrue("\\begin{verbatim}" in result)
        self.assertTrue("def hello():" in result)
        self.assertTrue("print('Hello')" in result)
        self.assertTrue("\\end{verbatim}" in result)

    def test_math(self):
        md = "$E=mc^2$"
        result = self.converter.convert(md).strip()
        self.assertTrue("$E=mc^2$" in result)

        md = "$$\\int_{a}^{b} f(x) \\, dx$$"
        result = self.converter.convert(md).strip()
        self.assertTrue("\\int_{a}^{b} f(x) \\, dx" in result)

    def test_link(self):
        md = "[链接文本](https://example.com)"
        expected = "\\href{https://example.com}{链接文本}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_image(self):
        md = "![图片描述](image.png)"
        expected = "\\includegraphics{image.png}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_unordered_list(self):
        md = "* 列表项1\n* 列表项2"
        expected = "\\begin{itemize}\n  \\item 列表项1\n  \\item 列表项2\n\\end{itemize}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_ordered_list(self):
        md = "1. 有序列表项1\n2. 有序列表项2"
        expected = "\\begin{enumerate}\n  \\item 有序列表项1\n  \\item 有序列表项2\n\\end{enumerate}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_math_with_underscore(self):
        md = "数学公式 $a_1 + b_2$ 和代码 `a_b`"
        expected = "数学公式 $a_1 + b_2$ 和代码 \\texttt{a\\_b}"
        self.assertEqual(self.converter.convert(md).strip(), expected)

    def test_code_block_with_special_chars(self):
        md = "```\n{\\textbf{code}}\n```"
        expected = "\\begin{verbatim}\n{\\textbf{code}}\n\\end{verbatim}"
        self.assertEqual(self.converter.convert(md).strip(), expected)


if __name__ == "__main__":
    unittest.main()