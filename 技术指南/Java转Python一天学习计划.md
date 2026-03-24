# Java 程序员的 Python 速成指南 (1 Day)

## 🎯 目标
利用你扎实的 Java 基础，在一天内掌握 Python 的核心语法与特性，并能编写实用的脚本程序。

## 💡 核心思维转换
在开始写代码前，请先调整思维模式：

| 特性 | Java (严谨工业风) | Python (简洁胶水风) |
| :--- | :--- | :--- |
| **类型系统** | 静态强类型 (`int x = 10;`) | 动态强类型 (`x = 10`) |
| **代码块** | 大括号 `{ ... }` | **缩进 (Indentation)** |
| **运行方式** | 编译 -> JVM (`javac` -> `java`) | 解释执行 (`python script.py`) |
| **面向对象** | 一切皆对象，必须写类 | 支持面向对象，但也支持函数式和脚本 |
| **命名规范** | `camelCase` (驼峰) | `snake_case` (蛇形) |

---

## 📅 上午：基础语法映射

### 1. 变量与打印
*   **Java**: `System.out.println("Val: " + x);`
*   **Python**: `print(f"Val: {x}")` (f-string 是最推荐的格式化方式)

### 2. 核心数据结构 (对比)

| Java | Python | 特性 |
| :--- | :--- | :--- |
| `Array` / `ArrayList` | **`List`** `[]` | 混合类型，支持负索引，支持切片 |
| `HashMap` | **`Dict`** `{}` | Key 可以是任何不可变对象 |
| `HashSet` | **`Set`** `{}` | 自动去重 |
| `null` | **`None`** | 这里的 `None` 是一个单例对象 |
| `true` / `false` | **`True`** / **`False`** | 首字母大写 |

### 3. 控制流
Python 省略了括号，改用冒号 `:` 和缩进。

**条件判断:**
```python
if score > 90:
    print("A")
elif score > 60:  # 注意是 elif 不是 else if
    print("B")
else:
    print("C")
```

**循环:**
```python
# 相当于 Java 的 for (String name : names)
for name in names:
    print(name)

# 相当于 Java 的 for (int i = 0; i < 5; i++)
for i in range(5):
    print(i)
```

👉 **实战练习**: 运行 `python_fast_track/01_basics.py`

---

## ☀️ 下午：面向对象与模块化

### 1. 类的定义
*   **self**: 相当于 Java 的 `this`，但 Python 强制要求在定义方法时作为第一个参数显式写出来。
*   **__init__**: 相当于 Java 的构造函数。
*   **没有 private/public**: Python 约定以 `_` 开头的变量为内部使用，但并非强制私有。

```python
class User:
    def __init__(self, name):
        self.name = name  # 实例变量
    
    def login(self):      # 必须写 self
        print(f"{self.name} logged in")
```

### 2. 异常处理
*   `try` ... `except` (不是 catch) ... `finally`

```python
try:
    1 / 0
except ZeroDivisionError as e:
    print("除零错误")
except Exception as e:
    print("其他错误")
finally:
    print("清理")
```

👉 **实战练习**: 运行 `python_fast_track/02_oop.py`

---

## 🌙 晚上：进阶特性 (Pythonic)

这是 Python 最迷人的地方，也是 Java 程序员最容易错过的部分。

### 1. 列表推导式 (List Comprehension)
用一行代码替代 Java 的 Stream API 或循环。
```python
# 生成 0-9 的平方列表
squares = [x * x for x in range(10)]

# 过滤偶数
evens = [x for x in range(10) if x % 2 == 0]
```

### 2. 上下文管理器 (Context Manager)
相当于 Java 的 `try-with-resources`，但更简洁。
```python
with open("data.txt", "r") as f:
    content = f.read()
# 离开 with 块后，文件自动关闭
```

### 3. 解包 (Unpacking)
```python
a, b = 1, 2  # 多变量赋值
x, y = y, x  # 交换变量，不需要临时变量 temp
```

👉 **实战练习**: 运行 `python_fast_track/03_advanced.py`

---

## 🚀 下一步学习建议

1.  **Web 开发**: 学习 `FastAPI` (类似 Spring Boot) 或 `Django`。
2.  **数据处理**: 学习 `Pandas` (Excel/SQL 的 Python 版)。
3.  **脚本自动化**: 学习 `requests` (HTTP 请求) 和 `os/shutil` (文件系统操作)。

## 📂 附录：示例代码结构
已为您在 `python_fast_track` 目录下准备了可运行的代码：
*   `01_basics.py`: 基础语法与数据结构
*   `02_oop.py`: 类、继承与多态
*   `03_advanced.py`: 推导式、装饰器与文件 IO

请按顺序阅读并运行这些文件，祝您学习愉快！
