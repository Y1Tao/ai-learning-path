def useful_function():
    print("  -> [lib_example] useful_function 被调用了")

print("[lib_example] 这一行代码在文件被加载时就会执行")

if __name__ == "__main__":
    print("[lib_example] 这是一个固定写法：只有直接运行此文件时，这里才会执行")
    print("[lib_example] 通常在这里写测试代码或主程序入口")
    useful_function()
else:
    print("[lib_example] 这是一个固定写法：当文件被作为模块导入时，这里会执行（如果有 else 的话）")
