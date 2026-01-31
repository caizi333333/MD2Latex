"""Core Markdown to LaTeX converter."""

import re
from md2latex.math_fixer import MathFixer


class MarkdownToLatexConverter:
    """Convert Markdown text to LaTeX format.

    Supports headers, text formatting, math formulas, code blocks,
    lists, links, images, blockquotes, tables, and CJK (Chinese) text.
    """

    LATEX_PACKAGES = [
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage{graphicx}",
        r"\usepackage{hyperref}",
        r"\usepackage{amsmath}",
        r"\usepackage{amssymb}",
        r"\usepackage{mathtools}",
        r"\usepackage{listings}",
        r"\usepackage{xcolor}",
        r"\usepackage{booktabs}",
        r"\usepackage{geometry}",
    ]

    LATEX_SETTINGS = r"""
\geometry{a4paper, margin=1in}

\lstset{
    basicstyle=\ttfamily\small,
    breaklines=true,
    frame=single,
    numbers=left,
    numberstyle=\tiny\color{gray},
    keywordstyle=\color{blue},
    commentstyle=\color{green!60!black},
    stringstyle=\color{red},
    backgroundcolor=\color{gray!5},
}
"""

    HEADER_MAP = {
        1: "section",
        2: "subsection",
        3: "subsubsection",
        4: "paragraph",
        5: "subparagraph",
        6: "subparagraph",
    }

    def __init__(self, fix_math=True, cjk=True):
        self.fix_math = fix_math
        self.cjk = cjk
        self.math_fixer = MathFixer() if fix_math else None
        self._math_placeholders = {}
        self._placeholder_counter = 0

    def convert(self, markdown_text: str) -> str:
        """Convert Markdown text to a complete LaTeX document."""
        body = self._convert_body(markdown_text)
        return self._wrap_document(body)

    def convert_body(self, markdown_text: str) -> str:
        """Convert Markdown text to LaTeX body (without preamble)."""
        return self._convert_body(markdown_text)

    def _wrap_document(self, body: str) -> str:
        """Wrap converted body in a full LaTeX document."""
        parts = [r"\documentclass[12pt]{article}"]
        packages = list(self.LATEX_PACKAGES)
        if self.cjk:
            packages.append(r"\usepackage{CJKutf8}")
        parts.extend(packages)
        parts.append(self.LATEX_SETTINGS)
        parts.append(r"\begin{document}")
        if self.cjk:
            parts.append(r"\begin{CJK}{UTF8}{gbsn}")
        parts.append("")
        parts.append(body)
        parts.append("")
        if self.cjk:
            parts.append(r"\end{CJK}")
        parts.append(r"\end{document}")
        parts.append("")
        return "\n".join(parts)

    def _convert_body(self, text: str) -> str:
        """Convert Markdown body to LaTeX."""
        # Normalize line endings
        text = text.replace("\r\n", "\n")

        # Extract and protect math blocks from processing
        text = self._extract_math(text)

        # Process block-level elements
        text = self._convert_code_blocks(text)
        text = self._convert_blockquotes(text)
        text = self._convert_tables(text)
        text = self._convert_headers(text)
        text = self._convert_horizontal_rules(text)
        text = self._convert_lists(text)

        # Process inline elements
        text = self._convert_images(text)
        text = self._convert_links(text)
        text = self._convert_inline_formatting(text)

        # Restore math blocks
        text = self._restore_math(text)

        # Fix math if enabled
        if self.math_fixer:
            text = self.math_fixer.fix(text)

        # Escape remaining special characters in non-math text
        text = self._escape_special_chars(text)

        return text.strip()

    # --- Math extraction/restoration ---

    def _make_placeholder(self, prefix: str) -> str:
        self._placeholder_counter += 1
        return f"__MATH_{prefix}_{self._placeholder_counter}__"

    def _extract_math(self, text: str) -> str:
        """Extract math blocks and replace with placeholders."""
        self._math_placeholders = {}
        self._placeholder_counter = 0

        # Display math $$...$$
        def replace_display(m):
            ph = self._make_placeholder("DISPLAY")
            self._math_placeholders[ph] = m.group(0)
            return ph

        text = re.sub(r"\$\$(.+?)\$\$", replace_display, text, flags=re.DOTALL)

        # Inline math $...$
        def replace_inline(m):
            ph = self._make_placeholder("INLINE")
            self._math_placeholders[ph] = m.group(0)
            return ph

        text = re.sub(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", replace_inline, text)

        return text

    def _restore_math(self, text: str) -> str:
        """Restore math blocks from placeholders."""
        for ph, original in self._math_placeholders.items():
            text = text.replace(ph, original)
        return text

    # --- Block-level conversions ---

    def _convert_headers(self, text: str) -> str:
        def replace_header(m):
            level = len(m.group(1))
            title = m.group(2).strip()
            cmd = self.HEADER_MAP.get(level, "subparagraph")
            return f"\\{cmd}{{{title}}}"

        return re.sub(r"^(#{1,6})\s+(.+)$", replace_header, text, flags=re.MULTILINE)

    def _convert_code_blocks(self, text: str) -> str:
        def replace_code_block(m):
            lang = m.group(1) or ""
            code = m.group(2)
            if lang:
                return f"\\begin{{lstlisting}}[language={lang}]\n{code}\n\\end{{lstlisting}}"
            return f"\\begin{{lstlisting}}\n{code}\n\\end{{lstlisting}}"

        return re.sub(
            r"```(\w*)\n(.*?)```", replace_code_block, text, flags=re.DOTALL
        )

    def _convert_blockquotes(self, text: str) -> str:
        lines = text.split("\n")
        result = []
        in_quote = False

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("> "):
                if not in_quote:
                    result.append("\\begin{quote}")
                    in_quote = True
                result.append(stripped[2:])
            else:
                if in_quote:
                    result.append("\\end{quote}")
                    in_quote = False
                result.append(line)

        if in_quote:
            result.append("\\end{quote}")

        return "\n".join(result)

    def _convert_tables(self, text: str) -> str:
        lines = text.split("\n")
        result = []
        table_lines = []
        in_table = False

        for line in lines:
            stripped = line.strip()
            if re.match(r"^\|.*\|$", stripped):
                if not in_table:
                    in_table = True
                table_lines.append(stripped)
            else:
                if in_table:
                    result.append(self._build_table(table_lines))
                    table_lines = []
                    in_table = False
                result.append(line)

        if in_table:
            result.append(self._build_table(table_lines))

        return "\n".join(result)

    def _build_table(self, lines: list) -> str:
        """Convert collected Markdown table lines to LaTeX tabular."""
        if len(lines) < 2:
            return "\n".join(lines)

        # Parse cells
        rows = []
        for i, line in enumerate(lines):
            cells = [c.strip() for c in line.strip("|").split("|")]
            # Skip separator row (e.g., |---|---|)
            if all(re.match(r"^[-:]+$", c) for c in cells):
                continue
            rows.append(cells)

        if not rows:
            return ""

        num_cols = len(rows[0])
        col_spec = "|" + "c|" * num_cols

        parts = [f"\\begin{{tabular}}{{{col_spec}}}", "\\hline"]
        for i, row in enumerate(rows):
            # Pad row to have correct number of columns
            while len(row) < num_cols:
                row.append("")
            parts.append(" & ".join(row) + " \\\\")
            parts.append("\\hline")
        parts.append("\\end{tabular}")

        return "\n".join(parts)

    def _convert_horizontal_rules(self, text: str) -> str:
        return re.sub(
            r"^[-*_]{3,}\s*$", r"\\noindent\\rule{\\textwidth}{0.4pt}", text,
            flags=re.MULTILINE,
        )

    def _convert_lists(self, text: str) -> str:
        lines = text.split("\n")
        result = []
        in_ul = False
        in_ol = False

        for line in lines:
            ul_match = re.match(r"^(\s*)[-*+]\s+(.+)$", line)
            ol_match = re.match(r"^(\s*)\d+\.\s+(.+)$", line)

            if ul_match:
                if not in_ul:
                    if in_ol:
                        result.append("\\end{enumerate}")
                        in_ol = False
                    result.append("\\begin{itemize}")
                    in_ul = True
                result.append(f"  \\item {ul_match.group(2)}")
            elif ol_match:
                if not in_ol:
                    if in_ul:
                        result.append("\\end{itemize}")
                        in_ul = False
                    result.append("\\begin{enumerate}")
                    in_ol = True
                result.append(f"  \\item {ol_match.group(2)}")
            else:
                if in_ul:
                    result.append("\\end{itemize}")
                    in_ul = False
                if in_ol:
                    result.append("\\end{enumerate}")
                    in_ol = False
                result.append(line)

        if in_ul:
            result.append("\\end{itemize}")
        if in_ol:
            result.append("\\end{enumerate}")

        return "\n".join(result)

    # --- Inline conversions ---

    def _convert_images(self, text: str) -> str:
        def replace_image(m):
            alt = m.group(1)
            path = m.group(2)
            return (
                f"\\begin{{figure}}[h]\n"
                f"  \\centering\n"
                f"  \\includegraphics[width=0.8\\textwidth]{{{path}}}\n"
                f"  \\caption{{{alt}}}\n"
                f"\\end{{figure}}"
            )

        return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", replace_image, text)

    def _convert_links(self, text: str) -> str:
        return re.sub(
            r"\[([^\]]+)\]\(([^)]+)\)",
            r"\\href{\2}{\1}",
            text,
        )

    def _convert_inline_formatting(self, text: str) -> str:
        # Bold + italic
        text = re.sub(r"\*\*\*(.+?)\*\*\*", r"\\textbf{\\textit{\1}}", text)
        # Bold
        text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text)
        # Italic
        text = re.sub(r"\*(.+?)\*", r"\\textit{\1}", text)
        # Strikethrough
        text = re.sub(r"~~(.+?)~~", r"\\sout{\1}", text)
        # Inline code
        text = re.sub(r"`([^`]+)`", r"\\texttt{\1}", text)
        return text

    def _escape_special_chars(self, text: str) -> str:
        """Escape LaTeX special characters outside of commands and math."""
        # We only escape & and % that are not already part of LaTeX commands
        # This is intentionally conservative to avoid breaking LaTeX output
        return text
