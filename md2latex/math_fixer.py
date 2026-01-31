"""Math formula fixer for LaTeX output.

Fixes common math formula errors that occur during Markdown-to-LaTeX
conversion, especially issues encountered in Overleaf compilation.
"""

import re


class MathFixer:
    """Fix common math formula errors in LaTeX text."""

    def fix(self, text: str) -> str:
        """Apply all math fixes to the given LaTeX text."""
        text = self._fix_nested_braces(text)
        text = self._fix_sum_subscripts(text)
        text = self._fix_prod_subscripts(text)
        text = self._fix_lim_subscripts(text)
        text = self._fix_text_in_math(text)
        text = self._fix_double_superscript(text)
        text = self._fix_double_subscript(text)
        text = self._fix_mismatched_braces(text)
        text = self._fix_empty_groups(text)
        return text

    def _fix_nested_braces(self, text: str) -> str:
        """Fix nested brace issues like \\textit{{text}} -> \\text{text}."""
        # \textit{{...}} -> \text{...}
        text = re.sub(r"\\textit\{\{(.+?)\}\}", r"\\text{\1}", text)
        # \textbf{{...}} -> \textbf{...}
        text = re.sub(r"\\textbf\{\{(.+?)\}\}", r"\\textbf{\1}", text)
        return text

    def _fix_sum_subscripts(self, text: str) -> str:
        r"""Fix sum notation: \sum{i=1}^{n} -> \sum_{i=1}^{n}."""
        text = re.sub(
            r"\\sum\{([^}]+)\}\^",
            r"\\sum_{\1}^",
            text,
        )
        return text

    def _fix_prod_subscripts(self, text: str) -> str:
        r"""Fix product notation: \prod{i=1}^{n} -> \prod_{i=1}^{n}."""
        text = re.sub(
            r"\\prod\{([^}]+)\}\^",
            r"\\prod_{\1}^",
            text,
        )
        return text

    def _fix_lim_subscripts(self, text: str) -> str:
        r"""Fix limit notation: \lim{x \to 0} -> \lim_{x \to 0}."""
        text = re.sub(
            r"\\lim\{([^}]+)\}",
            r"\\lim_{\1}",
            text,
        )
        return text

    def _fix_text_in_math(self, text: str) -> str:
        r"""Fix text commands in math: \textit{text} -> \text{text} inside math."""

        def replace_in_math(m):
            math_content = m.group(0)
            math_content = re.sub(r"\\textit\{", r"\\text{", math_content)
            math_content = re.sub(r"\\textbf\{", r"\\mathbf{", math_content)
            return math_content

        # Apply inside display math
        text = re.sub(r"\$\$.+?\$\$", replace_in_math, text, flags=re.DOTALL)
        # Apply inside inline math
        text = re.sub(
            r"(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)", replace_in_math, text
        )
        return text

    def _fix_double_superscript(self, text: str) -> str:
        """Fix double superscript: x^a^b -> x^{a^{b}}."""
        text = re.sub(
            r"([a-zA-Z0-9}])\^([a-zA-Z0-9]+)\^([a-zA-Z0-9]+)",
            r"\1^{\2^{\3}}",
            text,
        )
        return text

    def _fix_double_subscript(self, text: str) -> str:
        """Fix double subscript: x_a_b -> x_{a_{b}}."""
        text = re.sub(
            r"([a-zA-Z0-9}])_([a-zA-Z0-9]+)_([a-zA-Z0-9]+)",
            r"\1_{\2_{\3}}",
            text,
        )
        return text

    def _fix_mismatched_braces(self, text: str) -> str:
        """Fix simple mismatched braces by removing orphaned braces."""
        lines = text.split("\n")
        fixed_lines = []
        for line in lines:
            open_count = line.count("{")
            close_count = line.count("}")
            if open_count > close_count:
                line += "}" * (open_count - close_count)
            fixed_lines.append(line)
        return "\n".join(fixed_lines)

    def _fix_empty_groups(self, text: str) -> str:
        """Remove empty subscript/superscript groups: x_{} -> x, x^{} -> x."""
        text = re.sub(r"_\{\s*\}", "", text)
        text = re.sub(r"\^\{\s*\}", "", text)
        return text
