# 03_advanced.py - Pythonic 特性 (Java 程序员必须掌握的“语法糖”)

def main():
    print("--- 1. 列表推导式 (List Comprehension) ---")
    nums = [1, 2, 3, 4, 5]
    
    # Java Stream: nums.stream().map(n -> n * n).collect(Collectors.toList());
    squares = [n * n for n in nums]
    print(f"Squares: {squares}")
    
    # Java Stream: nums.stream().filter(n -> n % 2 == 0).collect(...);
    evens = [n for n in nums if n % 2 == 0]
    print(f"Evens: {evens}")

    print("\n--- 2. 上下文管理器 (Context Manager) ---")
    # Java: try (BufferedReader br = new BufferedReader(...)) { ... }
    # 自动处理文件关闭，即便是发生异常
    try:
        with open("test_file.txt", "w", encoding="utf-8") as f:
            f.write("Hello Python File IO")
        print("文件写入成功")
    except IOError as e:
        print(f"文件操作失败: {e}")

    print("\n--- 3. 装饰器 (Decorator) ---")
    # 类似于 Java 的 AOP 或注解，但更动态
    
    def simple_logger(func):
        def wrapper(*args, **kwargs):
            print(f"[Log] Before calling {func.__name__}")
            result = func(*args, **kwargs)
            print(f"[Log] After calling {func.__name__}")
            return result
        return wrapper

    @simple_logger
    def add(a, b):
        return a + b

    # 调用 add 时，实际上调用的是 wrapper
    print(f"Result: {add(3, 5)}")

if __name__ == "__main__":
    main()
