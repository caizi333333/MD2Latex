#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="md2latex",
    version="0.1.0",
    author="MD2LaTeX Team",
    author_email="example@example.com",
    description="一个将Markdown转换为LaTeX的工具，支持数学公式自动修复",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/md2latex",
    packages=find_packages(),
    py_modules=["md2latex", "md2latex_improved", "md2latex_cli", "md2latex_gui", "fix_math_errors", "run"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        # 基本依赖，如果有的话
    ],
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "black",
            "flake8",
        ],
        "gui": [
            # GUI可能需要的额外依赖
        ],
    },
    entry_points={
        "console_scripts": [
            "md2latex=md2latex:main",
            "md2latex-improved=md2latex_improved:main",
            "md2latex-cli=md2latex_cli:main",
            "md2latex-gui=md2latex_gui:main",
            "fix-math-errors=fix_math_errors:main",
        ],
    },
    include_package_data=True,
    keywords="markdown, latex, converter, math, formula",
    project_urls={
        "Bug Reports": "https://github.com/username/md2latex/issues",
        "Source": "https://github.com/username/md2latex",
        "Documentation": "https://github.com/username/md2latex/blob/main/README.md",
    },
)