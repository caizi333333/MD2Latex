#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MD2LaTeX GUI界面

这个脚本提供了一个简单的图形用户界面来使用MD2LaTeX工具。
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from md2latex import MD2LaTeX


class MD2LaTeXGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("MD2LaTeX 转换工具")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        self.converter = MD2LaTeX()
        
        self.create_widgets()
        self.create_menu()
        
    def create_widgets(self):
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建顶部控制区域
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 输入文件选择
        ttk.Label(control_frame, text="Markdown文件:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.input_path = tk.StringVar()
        ttk.Entry(control_frame, textvariable=self.input_path, width=50).grid(row=0, column=1, sticky=tk.EW, padx=5, pady=5)
        ttk.Button(control_frame, text="浏览...", command=self.browse_input_file).grid(row=0, column=2, padx=5, pady=5)
        
        # 输出文件选择
        ttk.Label(control_frame, text="LaTeX文件:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.output_path = tk.StringVar()
        ttk.Entry(control_frame, textvariable=self.output_path, width=50).grid(row=1, column=1, sticky=tk.EW, padx=5, pady=5)
        ttk.Button(control_frame, text="浏览...", command=self.browse_output_file).grid(row=1, column=2, padx=5, pady=5)
        
        # 批量转换选项
        self.batch_mode = tk.BooleanVar(value=False)
        ttk.Checkbutton(control_frame, text="批量转换目录中的所有.md文件", variable=self.batch_mode, 
                       command=self.toggle_batch_mode).grid(row=2, column=0, columnspan=3, sticky=tk.W, padx=5, pady=5)
        
        # 预览选项
        self.preview_pdf = tk.BooleanVar(value=False)
        ttk.Checkbutton(control_frame, text="转换后生成PDF预览（需要安装TeX环境）", 
                       variable=self.preview_pdf).grid(row=3, column=0, columnspan=3, sticky=tk.W, padx=5, pady=5)
        
        # 转换按钮
        ttk.Button(control_frame, text="转换", command=self.convert).grid(row=4, column=0, columnspan=3, pady=10)
        
        # 设置列权重
        control_frame.columnconfigure(1, weight=1)
        
        # 创建文本区域
        text_frame = ttk.Frame(main_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建左右分栏
        paned_window = ttk.PanedWindow(text_frame, orient=tk.HORIZONTAL)
        paned_window.pack(fill=tk.BOTH, expand=True)
        
        # Markdown预览
        md_frame = ttk.LabelFrame(paned_window, text="Markdown 预览")
        self.md_text = scrolledtext.ScrolledText(md_frame, wrap=tk.WORD)
        self.md_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        paned_window.add(md_frame, weight=1)
        
        # LaTeX预览
        latex_frame = ttk.LabelFrame(paned_window, text="LaTeX 预览")
        self.latex_text = scrolledtext.ScrolledText(latex_frame, wrap=tk.WORD)
        self.latex_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        paned_window.add(latex_frame, weight=1)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM, pady=(5, 0))
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="打开Markdown文件", command=self.browse_input_file)
        file_menu.add_command(label="保存LaTeX文件", command=self.save_latex)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        menubar.add_cascade(label="文件", menu=file_menu)
        
        # 编辑菜单
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="实时预览", command=self.preview_conversion)
        menubar.add_cascade(label="编辑", menu=edit_menu)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="使用说明", command=self.show_help)
        help_menu.add_command(label="关于", command=self.show_about)
        menubar.add_cascade(label="帮助", menu=help_menu)
        
        self.root.config(menu=menubar)
    
    def browse_input_file(self):
        if self.batch_mode.get():
            directory = filedialog.askdirectory(title="选择包含Markdown文件的目录")
            if directory:
                self.input_path.set(directory)
        else:
            file_path = filedialog.askopenfilename(title="选择Markdown文件", 
                                                filetypes=[("Markdown文件", "*.md"), ("所有文件", "*.*")])
            if file_path:
                self.input_path.set(file_path)
                # 自动设置输出路径
                base_name = os.path.splitext(file_path)[0]
                self.output_path.set(f"{base_name}.tex")
                
                # 加载文件内容到预览区
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.md_text.delete(1.0, tk.END)
                        self.md_text.insert(tk.END, content)
                        self.preview_conversion()
                except Exception as e:
                    messagebox.showerror("错误", f"无法读取文件：{str(e)}")
    
    def browse_output_file(self):
        if self.batch_mode.get():
            directory = filedialog.askdirectory(title="选择LaTeX文件输出目录")
            if directory:
                self.output_path.set(directory)
        else:
            file_path = filedialog.asksaveasfilename(title="保存LaTeX文件", 
                                                 defaultextension=".tex", 
                                                 filetypes=[("LaTeX文件", "*.tex"), ("所有文件", "*.*")])
            if file_path:
                self.output_path.set(file_path)
    
    def toggle_batch_mode(self):
        if self.batch_mode.get():
            # 切换到批量模式
            if self.input_path.get() and not os.path.isdir(self.input_path.get()):
                self.input_path.set(os.path.dirname(self.input_path.get()))
            if self.output_path.get() and not os.path.isdir(self.output_path.get()):
                self.output_path.set(os.path.dirname(self.output_path.get()))
        else:
            # 切换到单文件模式
            if self.input_path.get() and os.path.isdir(self.input_path.get()):
                self.input_path.set("")
            if self.output_path.get() and os.path.isdir(self.output_path.get()):
                self.output_path.set("")
    
    def convert(self):
        input_path = self.input_path.get()
        output_path = self.output_path.get()
        
        if not input_path:
            messagebox.showerror("错误", "请选择输入文件或目录")
            return
        
        if self.batch_mode.get():
            # 批量转换模式
            if not os.path.isdir(input_path):
                messagebox.showerror("错误", "批量模式下，输入路径必须是目录")
                return
            
            output_dir = output_path if output_path else input_path
            if not os.path.isdir(output_dir):
                try:
                    os.makedirs(output_dir)
                except Exception as e:
                    messagebox.showerror("错误", f"无法创建输出目录：{str(e)}")
                    return
            
            md_files = [f for f in os.listdir(input_path) if f.endswith('.md')]
            if not md_files:
                messagebox.showinfo("信息", f"目录 '{input_path}' 中没有找到.md文件")
                return
            
            success_count = 0
            for md_file in md_files:
                in_path = os.path.join(input_path, md_file)
                out_path = os.path.join(output_dir, os.path.splitext(md_file)[0] + '.tex')
                
                self.status_var.set(f"正在转换：{md_file}")
                self.root.update_idletasks()
                
                if self.converter.convert_file(in_path, out_path):
                    success_count += 1
                    
                    if self.preview_pdf.get():
                        self.compile_latex(out_path)
            
            self.status_var.set(f"批量转换完成：共 {len(md_files)} 个文件，成功 {success_count} 个")
            messagebox.showinfo("完成", f"批量转换完成：共 {len(md_files)} 个文件，成功 {success_count} 个")
        
        else:
            # 单文件转换模式
            if not os.path.isfile(input_path):
                messagebox.showerror("错误", "请选择有效的Markdown文件")
                return
            
            self.status_var.set("正在转换...")
            self.root.update_idletasks()
            
            if self.converter.convert_file(input_path, output_path):
                self.status_var.set(f"转换成功：'{input_path}' -> '{output_path}'")
                messagebox.showinfo("成功", f"转换成功：'{input_path}' -> '{output_path}'")
                
                # 加载转换后的LaTeX文件到预览区
                try:
                    with open(output_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.latex_text.delete(1.0, tk.END)
                        self.latex_text.insert(tk.END, content)
                except Exception as e:
                    messagebox.showerror("错误", f"无法读取转换后的文件：{str(e)}")
                
                if self.preview_pdf.get():
                    self.compile_latex(output_path)
            else:
                self.status_var.set("转换失败")
                messagebox.showerror("错误", "转换过程中出错，请检查输入文件格式")
    
    def preview_conversion(self):
        """
        实时预览转换结果
        """
        md_content = self.md_text.get(1.0, tk.END)
        if md_content.strip():
            try:
                latex_content = self.converter.convert(md_content)
                
                # 添加LaTeX文档结构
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
                
                self.latex_text.delete(1.0, tk.END)
                self.latex_text.insert(tk.END, latex_document)
                self.status_var.set("预览已更新")
            except Exception as e:
                self.status_var.set(f"预览更新失败：{str(e)}")
    
    def save_latex(self):
        """
        保存当前LaTeX预览内容到文件
        """
        latex_content = self.latex_text.get(1.0, tk.END)
        if not latex_content.strip():
            messagebox.showinfo("信息", "没有LaTeX内容可保存")
            return
        
        file_path = filedialog.asksaveasfilename(title="保存LaTeX文件", 
                                             defaultextension=".tex", 
                                             filetypes=[("LaTeX文件", "*.tex"), ("所有文件", "*.*")])
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(latex_content)
                self.status_var.set(f"已保存到：{file_path}")
                messagebox.showinfo("成功", f"已保存到：{file_path}")
            except Exception as e:
                messagebox.showerror("错误", f"保存文件时出错：{str(e)}")
    
    def compile_latex(self, tex_file):
        """
        尝试使用pdflatex编译LaTeX文件生成PDF
        """
        try:
            import subprocess
            self.status_var.set(f"正在编译 {tex_file} 生成PDF...")
            self.root.update_idletasks()
            
            result = subprocess.run(['pdflatex', '-interaction=nonstopmode', tex_file], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                pdf_file = os.path.splitext(tex_file)[0] + '.pdf'
                if os.path.exists(pdf_file):
                    self.status_var.set(f"PDF生成成功：{pdf_file}")
                    messagebox.showinfo("成功", f"PDF生成成功：{pdf_file}")
                else:
                    self.status_var.set("编译过程中出现问题，未能生成PDF")
                    messagebox.showerror("错误", "编译过程中出现问题，未能生成PDF")
            else:
                self.status_var.set("编译失败，可能是LaTeX语法错误或缺少必要的LaTeX包")
                messagebox.showerror("编译失败", "可能是LaTeX语法错误或缺少必要的LaTeX包")
        
        except FileNotFoundError:
            self.status_var.set("错误：未找到pdflatex命令，请确保已安装TeX环境")
            messagebox.showerror("错误", "未找到pdflatex命令，请确保已安装TeX环境")
        except Exception as e:
            self.status_var.set(f"编译过程中出错：{str(e)}")
            messagebox.showerror("错误", f"编译过程中出错：{str(e)}")
    
    def show_help(self):
        help_text = """
使用说明：

1. 单文件转换：
   - 点击"浏览..."选择Markdown文件
   - 指定输出LaTeX文件路径（可选）
   - 点击"转换"按钮

2. 批量转换：
   - 勾选"批量转换目录中的所有.md文件"
   - 选择包含Markdown文件的目录
   - 指定输出目录（可选）
   - 点击"转换"按钮

3. 实时预览：
   - 在左侧编辑Markdown内容
   - 点击"编辑"菜单中的"实时预览"
   - 右侧将显示对应的LaTeX代码

4. 生成PDF：
   - 勾选"转换后生成PDF预览"
   - 需要安装TeX环境（如TeX Live、MiKTeX等）
        """
        messagebox.showinfo("使用说明", help_text)
    
    def show_about(self):
        about_text = """
MD2LaTeX 转换工具 v0.1.0

一个简单易用的Markdown转LaTeX转换工具。

支持的功能：
- 基本Markdown语法转换
- 数学公式支持
- 代码块和行内代码
- 批量转换
- PDF预览
        """
        messagebox.showinfo("关于", about_text)


def main():
    root = tk.Tk()
    app = MD2LaTeXGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()