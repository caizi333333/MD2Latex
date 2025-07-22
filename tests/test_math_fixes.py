import os
import sys
import unittest

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestMathFixes(unittest.TestCase):
    """测试数学公式修复功能"""
    
    def setUp(self):
        """测试前的设置"""
        try:
            from fix_math_errors import fix_math_errors
            self.fix_math_errors = fix_math_errors
        except ImportError:
            self.fail("无法导入fix_math_errors模块")
    
    def test_nested_braces(self):
        """测试嵌套大括号问题修复"""
        input_text = r"\textit{{text}}"
        expected = r"\text{text}"
        result = self.fix_math_errors(input_text)
        self.assertIn(expected, result)
    
    def test_sum_limits(self):
        """测试求和符号上下限问题修复"""
        input_text = r"\sum {i=1}^{N}"
        expected = r"\sum_{i=1}^{N}"
        result = self.fix_math_errors(input_text)
        self.assertIn(expected, result)
    
    def test_mismatched_parentheses(self):
        """测试括号不匹配问题修复"""
        input_text = r"\left( x + y \right"
        expected = r"\left( x + y \right)"
        result = self.fix_math_errors(input_text)
        self.assertIn(expected, result)

if __name__ == '__main__':
    unittest.main()