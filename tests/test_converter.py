"""Tests for the Markdown to LaTeX converter."""

import unittest
from md2latex.converter import MarkdownToLatexConverter


class TestConverterBasic(unittest.TestCase):
    def setUp(self):
        self.converter = MarkdownToLatexConverter(fix_math=False, cjk=False)

    def test_headers(self):
        body = self.converter.convert_body("# Title")
        self.assertIn(r"\section{Title}", body)

        body = self.converter.convert_body("## Subtitle")
        self.assertIn(r"\subsection{Subtitle}", body)

        body = self.converter.convert_body("### Sub-subtitle")
        self.assertIn(r"\subsubsection{Sub-subtitle}", body)

    def test_bold(self):
        body = self.converter.convert_body("**bold text**")
        self.assertIn(r"\textbf{bold text}", body)

    def test_italic(self):
        body = self.converter.convert_body("*italic text*")
        self.assertIn(r"\textit{italic text}", body)

    def test_bold_italic(self):
        body = self.converter.convert_body("***bold italic***")
        self.assertIn(r"\textbf{\textit{bold italic}}", body)

    def test_inline_code(self):
        body = self.converter.convert_body("`code`")
        self.assertIn(r"\texttt{code}", body)

    def test_code_block(self):
        md = "```python\nprint('hello')\n```"
        body = self.converter.convert_body(md)
        self.assertIn(r"\begin{lstlisting}[language=python]", body)
        self.assertIn("print('hello')", body)
        self.assertIn(r"\end{lstlisting}", body)

    def test_code_block_no_language(self):
        md = "```\nsome code\n```"
        body = self.converter.convert_body(md)
        self.assertIn(r"\begin{lstlisting}", body)

    def test_unordered_list(self):
        md = "- item 1\n- item 2\n- item 3"
        body = self.converter.convert_body(md)
        self.assertIn(r"\begin{itemize}", body)
        self.assertIn(r"\item item 1", body)
        self.assertIn(r"\item item 3", body)
        self.assertIn(r"\end{itemize}", body)

    def test_ordered_list(self):
        md = "1. first\n2. second\n3. third"
        body = self.converter.convert_body(md)
        self.assertIn(r"\begin{enumerate}", body)
        self.assertIn(r"\item first", body)
        self.assertIn(r"\end{enumerate}", body)

    def test_link(self):
        body = self.converter.convert_body("[click](https://example.com)")
        self.assertIn(r"\href{https://example.com}{click}", body)

    def test_image(self):
        body = self.converter.convert_body("![alt](image.png)")
        self.assertIn(r"\includegraphics", body)
        self.assertIn("image.png", body)
        self.assertIn(r"\caption{alt}", body)

    def test_blockquote(self):
        body = self.converter.convert_body("> quoted text")
        self.assertIn(r"\begin{quote}", body)
        self.assertIn("quoted text", body)
        self.assertIn(r"\end{quote}", body)

    def test_horizontal_rule(self):
        body = self.converter.convert_body("---")
        self.assertIn(r"\noindent\rule{\textwidth}{0.4pt}", body)

    def test_table(self):
        md = "| A | B |\n|---|---|\n| 1 | 2 |"
        body = self.converter.convert_body(md)
        self.assertIn(r"\begin{tabular}", body)
        self.assertIn("A & B", body)
        self.assertIn("1 & 2", body)
        self.assertIn(r"\end{tabular}", body)

    def test_inline_math_preserved(self):
        body = self.converter.convert_body("The formula $x^2 + y^2 = z^2$ is famous.")
        self.assertIn("$x^2 + y^2 = z^2$", body)

    def test_display_math_preserved(self):
        body = self.converter.convert_body("$$E = mc^2$$")
        self.assertIn("$$E = mc^2$$", body)

    def test_full_document(self):
        converter = MarkdownToLatexConverter(fix_math=False, cjk=True)
        result = converter.convert("# Hello")
        self.assertIn(r"\documentclass", result)
        self.assertIn(r"\begin{document}", result)
        self.assertIn(r"\begin{CJK}{UTF8}{gbsn}", result)
        self.assertIn(r"\section{Hello}", result)
        self.assertIn(r"\end{document}", result)

    def test_full_document_no_cjk(self):
        converter = MarkdownToLatexConverter(fix_math=False, cjk=False)
        result = converter.convert("# Hello")
        self.assertIn(r"\documentclass", result)
        self.assertNotIn("CJK", result)


class TestConverterMathIntegration(unittest.TestCase):
    def setUp(self):
        self.converter = MarkdownToLatexConverter(fix_math=True, cjk=False)

    def test_math_fix_applied(self):
        md = r"$\sum{i=1}^{n} x_i$"
        body = self.converter.convert_body(md)
        self.assertIn(r"\sum_{i=1}^{n}", body)


if __name__ == "__main__":
    unittest.main()
