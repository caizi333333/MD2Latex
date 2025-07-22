#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
MD2LaTeX 启动脚本

这个脚本用于启动MD2LaTeX的GUI或CLI界面。
"""

import sys
import os


def main():
    print("MD2LaTeX 转换工具 v0.1.0")
    print("\n请选择启动模式：")
    print("1. 图形界面 (GUI)")
    print("2. 命令行界面 (CLI)")
    print("3. 退出")
    
    try:
        choice = input("\n请输入选项 [1-3]: ")
        
        if choice == '1':
            try:
                import tkinter
                from md2latex_gui import main as gui_main
                gui_main()
            except ImportError:
                print("\n错误：无法启动图形界面，可能是tkinter库未安装")
                print("请使用以下命令安装tkinter：")
                print("  - 在Debian/Ubuntu上：sudo apt-get install python3-tk")
                print("  - 在Fedora上：sudo dnf install python3-tkinter")
                print("  - 在macOS上：brew install python-tk")
        
        elif choice == '2':
            from md2latex_cli import main as cli_main
            cli_main()
        
        elif choice == '3':
            print("\n感谢使用 MD2LaTeX 转换工具！")
            return
        
        else:
            print("\n无效的选项，请重新运行程序并选择有效选项")
    
    except KeyboardInterrupt:
        print("\n\n操作已取消，感谢使用 MD2LaTeX 转换工具！")
    except Exception as e:
        print(f"\n发生错误：{str(e)}")


if __name__ == "__main__":
    main()