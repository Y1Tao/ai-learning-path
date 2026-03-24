# 02_oop.py - 面向对象 (Java 对照版)

# Java: public class Person { ... }
class Person:
    # Java: static String species = "Human";
    species = "Human"  # 类变量 (Static variable)

    # Java: public Person(String name) { this.name = name; }
    def __init__(self, name):
        self.name = name  # 实例变量 (Instance variable)
        # 注意：self 相当于 Java 的 this，但必须显式作为第一个参数声明

    # Java: public void sayHello() { ... }
    def say_hello(self):
        print(f"Hello, I am {self.name}")

    # Java: @Override public String toString() { ... }
    def __str__(self):
        return f"[Person: {self.name}]"

# Java: public class Developer extends Person { ... }
class Developer(Person):
    def __init__(self, name, language):
        # Java: super(name);
        super().__init__(name)
        self.language = language
    
    # Override
    def say_hello(self):
        print(f"Hello, I code in {self.language}")

def main():
    p = Person("Alice")
    p.say_hello()
    print(p)  # 调用 __str__
    
    d = Developer("Bob", "Python")
    d.say_hello()
    
    # 多态
    people = [p, d]
    for person in people:
        # Duck Typing (鸭子类型): 只要有 say_hello 方法就能调用，不需要继承特定接口
        person.say_hello()

if __name__ == "__main__":
    main()
