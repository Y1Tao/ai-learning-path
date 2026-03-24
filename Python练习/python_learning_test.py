import unittest

class PythonLearningTest(unittest.TestCase):
    """
    一个用于学习和测试 Python 基础知识的测试类。
    包含对常用数据结构和语法的演示与验证。
    """

    def test_strings(self):
        """测试字符串操作"""
        print("\n--- Testing Strings ---")
        s = "Hello, Python"
        
        # 字符串切片
        self.assertEqual(s[0:5], "Hello")
        self.assertEqual(s[-6:], "Python")
        
        # 字符串方法
        self.assertTrue(s.startswith("Hello"))
        self.assertEqual(s.lower(), "hello, python")
        self.assertEqual(s.replace("Python", "World"), "Hello, World")
        print("String tests passed.")

    def test_lists(self):
        """测试列表操作"""
        print("\n--- Testing Lists ---")
        fruits = ["apple", "banana", "cherry"]
        
        # 添加元素
        fruits.append("date")
        self.assertIn("date", fruits)
        self.assertEqual(len(fruits), 4)
        
        # 列表推导式
        lengths = [len(f) for f in fruits]
        self.assertEqual(lengths, [5, 6, 6, 4])
        print("List tests passed.")

    def test_dictionaries(self):
        """测试字典操作"""
        print("\n--- Testing Dictionaries ---")
        person = {"name": "Alice", "age": 30}
        
        # 访问和修改
        self.assertEqual(person["name"], "Alice")
        person["city"] = "New York"
        
        # 键的存在性检查
        self.assertIn("city", person)
        self.assertEqual(person.get("unknown", "default"), "default")
        print("Dictionary tests passed.")

    def test_basic_math(self):
        """测试基本数学运算"""
        print("\n--- Testing Math ---")
        a = 10
        b = 3
        
        self.assertEqual(a + b, 13)
        self.assertEqual(a * b, 30)
        # 浮点除法
        self.assertAlmostEqual(a / b, 3.3333333333333335)
        # 整数除法
        self.assertEqual(a // b, 3)
        # 取模
        self.assertEqual(a % b, 1)
        print("Math tests passed.")

    def greet_users(names):
        """向用户打招呼"""
        for name in names:
            print(f"Hello, {name.title()}!")

if __name__ == '__main__':
    unittest.main()
