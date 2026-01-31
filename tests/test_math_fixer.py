"""Tests for the math formula fixer."""

import unittest
from md2latex.math_fixer import MathFixer


class TestMathFixer(unittest.TestCase):
    def setUp(self):
        self.fixer = MathFixer()

    def test_fix_nested_braces_textit(self):
        text = r"\textit{{some text}}"
        result = self.fixer.fix(text)
        self.assertEqual(result, r"\text{some text}")

    def test_fix_nested_braces_textbf(self):
        text = r"\textbf{{bold text}}"
        result = self.fixer.fix(text)
        self.assertEqual(result, r"\textbf{bold text}")

    def test_fix_sum_subscript(self):
        text = r"\sum{i=1}^{n}"
        result = self.fixer.fix(text)
        self.assertIn(r"\sum_{i=1}^{n}", result)

    def test_fix_prod_subscript(self):
        text = r"\prod{i=1}^{n}"
        result = self.fixer.fix(text)
        self.assertIn(r"\prod_{i=1}^{n}", result)

    def test_fix_lim_subscript(self):
        text = r"\lim{x \to 0}"
        result = self.fixer.fix(text)
        self.assertIn(r"\lim_{x \to 0}", result)

    def test_fix_text_in_display_math(self):
        text = r"$$\textit{where} x = 1$$"
        result = self.fixer.fix(text)
        self.assertIn(r"\text{where}", result)

    def test_fix_textbf_in_math(self):
        text = r"$$\textbf{result} = 42$$"
        result = self.fixer.fix(text)
        self.assertIn(r"\mathbf{result}", result)

    def test_fix_double_superscript(self):
        text = "x^a^b"
        result = self.fixer.fix(text)
        self.assertEqual(result, "x^{a^{b}}")

    def test_fix_double_subscript(self):
        text = "x_a_b"
        result = self.fixer.fix(text)
        self.assertEqual(result, "x_{a_{b}}")

    def test_fix_empty_subscript(self):
        text = r"x_{}"
        result = self.fixer.fix(text)
        self.assertEqual(result, "x")

    def test_fix_empty_superscript(self):
        text = r"x^{}"
        result = self.fixer.fix(text)
        self.assertEqual(result, "x")

    def test_no_change_for_correct_math(self):
        text = r"\sum_{i=1}^{n} x_i"
        result = self.fixer.fix(text)
        self.assertEqual(result, text)

    def test_mismatched_braces(self):
        text = r"\frac{a}{b"
        result = self.fixer.fix(text)
        # Should add closing brace
        self.assertEqual(result.count("{"), result.count("}"))


if __name__ == "__main__":
    unittest.main()
