#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="md2latex",
    version="0.1.0",
    author="MD2LaTeX Team",
    author_email="example@example.com",
    description="一个将Markdown转换为LaTeX的工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/md2latex",
    py_modules=["md2latex"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "md2latex=md2latex:main",
        ],
    },
)