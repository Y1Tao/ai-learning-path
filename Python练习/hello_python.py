def main():
    """
    这是一个普通的 Python 函数。
    """
    print("--- 欢迎来到 Python 世界 ---")
    
    # 1. 变量和打印
    greeting = "Hello, Python!"
    print(f"打印变量: {greeting}")

    # 2. 简单的数学运算
    a = 10
    b = 5
    result = a + b
    print(f"{a} + {b} = {result}")

    # 3. 条件判断 (如果不使用 unittest，我们需要自己用 if 来检查结果)
    if result == 15:
        print("验证成功: 结果确实是 15")
    else:
        print("验证失败: 结果不对")

    # 4. 循环
    print("\n数数演示:")
    for i in range(3):
        print(f"当前数字: {i}")

# 这是 Python 程序的标准入口检查
# 只有当这个文件被直接运行时，下面的代码块才会执行
if __name__ == "__main__":
    main()
