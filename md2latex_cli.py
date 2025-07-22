#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MD2LaTeX命令行界面

这个脚本提供了一个更友好的命令行界面来使用MD2LaTeX工具。
"""

import argparse
import os
import sys
from md2latex import MD2LaTeX


def main():
    parser = argparse.ArgumentParser(
        description='MD2LaTeX - 将Markdown文件转换为LaTeX格式',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('input', nargs='?', help='输入的Markdown文件路径')
    parser.add_argument('-o', '--output', help='输出的LaTeX文件路径（可选）')
    parser.add_argument('-v', '--version', action='version', version='MD2LaTeX 0.1.0')
    parser.add_argument('-b', '--batch', action='store_true', help='批量转换模式，输入为目录时转换其中所有.md文件')
    parser.add_argument('-p', '--preview', action='store_true', help='转换后尝试使用pdflatex编译生成PDF（需要安装TeX环境）')
    
    if len(sys.argv) == 1:
        # 如果没有参数，显示交互式界面
        show_interactive_menu()
        return
    
    args = parser.parse_args()
    
    if args.input is None:
        parser.print_help()
        return
    
    converter = MD2LaTeX()
    
    if args.batch and os.path.isdir(args.input):
        # 批量转换目录中的所有.md文件
        md_files = [f for f in os.listdir(args.input) if f.endswith('.md')]
        if not md_files:
            print(f"错误：目录 '{args.input}' 中没有找到.md文件")
            return
        
        success_count = 0
        for md_file in md_files:
            input_path = os.path.join(args.input, md_file)
            output_path = os.path.join(args.output if args.output else args.input, 
                                     os.path.splitext(md_file)[0] + '.tex')
            
            if converter.convert_file(input_path, output_path):
                success_count += 1
                
                if args.preview:
                    compile_latex(output_path)
        
        print(f"批量转换完成：共 {len(md_files)} 个文件，成功 {success_count} 个")
    else:
        # 转换单个文件
        if not os.path.exists(args.input):
            print(f"错误：输入文件 '{args.input}' 不存在")
            return
            
        if converter.convert_file(args.input, args.output):
            if args.preview and args.output:
                compile_latex(args.output)
            elif args.preview:
                base_name = os.path.splitext(args.input)[0]
                compile_latex(f"{base_name}.tex")


def show_interactive_menu():
    """
    显示交互式菜单
    """
    print("\n欢迎使用 MD2LaTeX 转换工具 v0.1.0\n")
    print("请选择操作：")
    print("1. 转换单个Markdown文件")
    print("2. 批量转换目录中的所有Markdown文件")
    print("3. 退出")
    
    choice = input("\n请输入选项 [1-3]: ")
    
    if choice == '1':
        input_file = input("\n请输入Markdown文件路径: ").strip()
        if not input_file:
            print("错误：必须提供输入文件路径")
            return
            
        output_file = input("请输入输出LaTeX文件路径（留空则自动生成）: ").strip()
        output_file = output_file if output_file else None
        
        preview = input("是否生成PDF预览？(y/n): ").lower() == 'y'
        
        converter = MD2LaTeX()
        if converter.convert_file(input_file, output_file):
            if preview:
                if output_file:
                    compile_latex(output_file)
                else:
                    base_name = os.path.splitext(input_file)[0]
                    compile_latex(f"{base_name}.tex")
    
    elif choice == '2':
        input_dir = input("\n请输入包含Markdown文件的目录路径: ").strip()
        if not input_dir or not os.path.isdir(input_dir):
            print("错误：必须提供有效的目录路径")
            return
            
        output_dir = input("请输入输出目录路径（留空则使用相同目录）: ").strip()
        output_dir = output_dir if output_dir else input_dir
        
        preview = input("是否生成PDF预览？(y/n): ").lower() == 'y'
        
        md_files = [f for f in os.listdir(input_dir) if f.endswith('.md')]
        if not md_files:
            print(f"错误：目录 '{input_dir}' 中没有找到.md文件")
            return
        
        converter = MD2LaTeX()
        success_count = 0
        
        for md_file in md_files:
            input_path = os.path.join(input_dir, md_file)
            output_path = os.path.join(output_dir, os.path.splitext(md_file)[0] + '.tex')
            
            if converter.convert_file(input_path, output_path):
                success_count += 1
                
                if preview:
                    compile_latex(output_path)
        
        print(f"批量转换完成：共 {len(md_files)} 个文件，成功 {success_count} 个")
    
    elif choice == '3':
        print("\n感谢使用 MD2LaTeX 转换工具！")
        return
    
    else:
        print("\n无效的选项，请重新运行程序并选择有效选项")


def compile_latex(tex_file):
    """
    尝试使用pdflatex编译LaTeX文件生成PDF
    """
    try:
        import subprocess
        print(f"正在编译 {tex_file} 生成PDF...")
        result = subprocess.run(['pdflatex', '-interaction=nonstopmode', tex_file], 
                               capture_output=True, text=True)
        
        if result.returncode == 0:
            pdf_file = os.path.splitext(tex_file)[0] + '.pdf'
            if os.path.exists(pdf_file):
                print(f"PDF生成成功：{pdf_file}")
            else:
                print("编译过程中出现问题，未能生成PDF")
        else:
            print("编译失败，可能是LaTeX语法错误或缺少必要的LaTeX包")
            print("错误信息：")
            print(result.stderr[:500] + ("..." if len(result.stderr) > 500 else ""))
    
    except FileNotFoundError:
        print("错误：未找到pdflatex命令，请确保已安装TeX环境")
    except Exception as e:
        print(f"编译过程中出错：{str(e)}")


if __name__ == "__main__":
    main()