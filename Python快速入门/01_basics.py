# 01_basics.py - 基础语法 (Java 对照版)

def main():
    print("--- 1. 变量与类型 ---")
    # Java: int x = 10; String s = "hello";
    x = 10          # 自动推断类型
    s = "hello"     # 无论是单引号还是双引号都可以
    print(f"x type: {type(x)}, s type: {type(s)}") # f-string 类似于 String.format
    
    print("\n--- 2. 列表 (List vs ArrayList) ---")
    # Java: List<String> list = new ArrayList<>(); list.add("Java");
    my_list = ["Java", "Python", "Go"]
    
    # 索引访问
    print(f"First: {my_list[0]}")      # my_list.get(0)
    print(f"Last: {my_list[-1]}")      # Python 特性：负索引
    
    # 切片 (Slicing) - Java 中很难做到的操作
    print(f"Sublist: {my_list[0:2]}")  # 取前两个
    
    # 遍历
    # Java: for(String item : list) { ... }
    for item in my_list:
        print(f"Loop: {item}")
        
    print("\n--- 3. 字典 (Dict vs HashMap) ---")
    # Java: Map<String, Integer> map = new HashMap<>(); map.put("age", 25);
    my_dict = {"name": "Trae", "age": 25}
    
    # 访问
    print(f"Name: {my_dict['name']}")  # map.get("name")
    
    # 安全获取
    print(f"City: {my_dict.get('city', 'Unknown')}") # map.getOrDefault("city", "Unknown")
    
    # 遍历
    # Java: for(Map.Entry<String, Integer> entry : map.entrySet())
    for key, value in my_dict.items():
        print(f"{key} -> {value}")

if __name__ == "__main__":
    main()
