import os
import sys
import unittest

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestBasicFunctionality(unittest.TestCase):
    """基本功能测试"""
    
    def test_import(self):
        """测试模块导入"""
        try:
            import md2latex
            self.assertTrue(True)
        except ImportError:
            self.fail("无法导入md2latex模块")
    
    def test_improved_import(self):
        """测试改进版模块导入"""
        try:
            import md2latex_improved
            self.assertTrue(True)
        except ImportError:
            self.fail("无法导入md2latex_improved模块")
    
    def test_fix_math_errors_import(self):
        """测试数学公式修复模块导入"""
        try:
            import fix_math_errors
            self.assertTrue(True)
        except ImportError:
            self.fail("无法导入fix_math_errors模块")

if __name__ == '__main__':
    unittest.main()