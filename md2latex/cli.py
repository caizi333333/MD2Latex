"""Command-line interface for MD2Latex."""

import argparse
import sys
import os
import glob

from md2latex.converter import MarkdownToLatexConverter


def main():
    parser = argparse.ArgumentParser(
        prog="md2latex",
        description="Convert Markdown files to LaTeX format.",
    )
    parser.add_argument("input", help="Input Markdown file or directory")
    parser.add_argument(
        "-o", "--output",
        help="Output LaTeX file (default: same name with .tex extension)",
    )
    parser.add_argument(
        "--no-fix-math",
        action="store_true",
        help="Disable automatic math formula fixing",
    )
    parser.add_argument(
        "--no-cjk",
        action="store_true",
        help="Disable CJK (Chinese) support in output",
    )
    parser.add_argument(
        "--body-only",
        action="store_true",
        help="Output only the LaTeX body without preamble",
    )
    parser.add_argument(
        "--batch",
        action="store_true",
        help="Batch convert all .md files in a directory",
    )

    args = parser.parse_args()

    converter = MarkdownToLatexConverter(
        fix_math=not args.no_fix_math,
        cjk=not args.no_cjk,
    )

    if args.batch or os.path.isdir(args.input):
        _batch_convert(args, converter)
    else:
        _single_convert(args, converter)


def _single_convert(args, converter: MarkdownToLatexConverter):
    """Convert a single Markdown file."""
    input_path = args.input

    if not os.path.isfile(input_path):
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        markdown_text = f.read()

    if args.body_only:
        result = converter.convert_body(markdown_text)
    else:
        result = converter.convert(markdown_text)

    output_path = args.output
    if output_path is None:
        output_path = os.path.splitext(input_path)[0] + ".tex"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"Converted: {input_path} -> {output_path}")


def _batch_convert(args, converter: MarkdownToLatexConverter):
    """Batch convert all .md files in a directory."""
    input_dir = args.input

    if not os.path.isdir(input_dir):
        print(f"Error: directory not found: {input_dir}", file=sys.stderr)
        sys.exit(1)

    md_files = glob.glob(os.path.join(input_dir, "**", "*.md"), recursive=True)

    if not md_files:
        print(f"No .md files found in {input_dir}")
        return

    output_dir = args.output or input_dir
    count = 0

    for md_file in md_files:
        rel_path = os.path.relpath(md_file, input_dir)
        tex_path = os.path.join(
            output_dir, os.path.splitext(rel_path)[0] + ".tex"
        )

        os.makedirs(os.path.dirname(tex_path), exist_ok=True)

        with open(md_file, "r", encoding="utf-8") as f:
            markdown_text = f.read()

        if args.body_only:
            result = converter.convert_body(markdown_text)
        else:
            result = converter.convert(markdown_text)

        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(result)

        print(f"Converted: {md_file} -> {tex_path}")
        count += 1

    print(f"\nBatch conversion complete: {count} file(s) converted.")


if __name__ == "__main__":
    main()
