import unittest

class TestRulesDemo(unittest.TestCase):
    
    # 1. 方法名规范：必须以 test_ 开头
    def test_addition(self):
        print("\n-> 执行 test_addition")
        self.assertEqual(1 + 1, 2)

    # 2. 参数规范：除了 self 不能有其他必填参数
    # 如果你定义了 def test_bad(self, arg): 运行时会报错
    def test_list_append(self):
        print("-> 执行 test_list_append")
        l = []
        l.append(1)
        self.assertEqual(l, [1])

    # 3. 辅助方法：不以 test_ 开头，不会被自动运行
    # 可以被其他测试方法调用
    def _helper_verify_positive(self, value):
        return value > 0

    def test_using_helper(self):
        print("-> 执行 test_using_helper")
        result = self._helper_verify_positive(10)
        self.assertTrue(result)

    # 4. 特殊方法：setUp 和 tearDown
    # 每次运行一个 test_ 方法前，都会先运行 setUp
    # 每次运行一个 test_ 方法后，都会运行 tearDown
    def setUp(self):
        print("\n[Setup] 准备环境...")

    def tearDown(self):
        print("[Teardown] 清理环境...")

if __name__ == '__main__':
    unittest.main()
