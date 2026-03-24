# Python 进阶学习计划 (阶段二)：工程化与实战

## 🎯 目标
从"会写脚本"进阶到"能做项目"。掌握 Python 在 Web 开发、数据处理和网络交互中的核心应用。

---

## 🛠️ 1. 工程化基础 (Setup)
Java 有 Maven/Gradle，Python 有 **pip**。

### 虚拟环境 (Virtual Environment)
为了避免依赖冲突（比如项目 A 用 Django 2，项目 B 用 Django 3），Python 推荐为每个项目创建独立环境。

```bash
# 1. 创建虚拟环境 (名为 venv)
python -m venv venv

# 2. 激活环境
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. 安装依赖
pip install -r python_phase2/requirements.txt
```

---

## 🌐 2. Web 开发: FastAPI (vs Spring Boot)
Java 程序员通常使用 Spring Boot。在 Python 中，**FastAPI** 是最现代、性能最强且最符合 Java 程序员直觉（强类型）的框架。

### 核心对比
| 特性 | Spring Boot | FastAPI |
| :--- | :--- | :--- |
| **入口** | `@SpringBootApplication` | `app = FastAPI()` |
| **DTO** | `class UserDto { ... }` | `class User(BaseModel): ...` |
| **路由** | `@GetMapping("/users")` | `@app.get("/users")` |
| **文档** | Swagger (需配置) | **自带** (访问 `/docs`) |

👉 **实战**: 运行 `python_phase2/web_api.py`
```bash
# 需先安装依赖
uvicorn python_phase2.web_api:app --reload
```

---

## 📊 3. 数据处理: Pandas (Excel/SQL Killer)
这是 Python 的杀手级应用。如果你需要处理 CSV、Excel 或进行数据清洗，Pandas 比 Java 的 POI 或 Stream API 快且简单得多。

### 核心概念
*   **DataFrame**: 相当于一张内存中的 Excel 表或 SQL 表。
*   **Series**: 相当于表中的一列。

👉 **实战**: 运行 `python_phase2/data_process.py`

---

## 🔗 4. 网络请求: Requests (HTTP Client)
Java 中你可能用过 HttpClient 或 OkHttp，代码通常比较繁琐。Python 的 `requests` 库以"给人类使用"著称。

```python
# Java: 极其繁琐的构建 Request, Client, 解析 Response...
# Python:
response = requests.get("https://api.github.com")
print(response.json())
```

👉 **实战**: 运行 `python_phase2/api_client.py`

---

## 📅 学习路径建议
1.  **安装依赖**: 务必先运行 `pip install -r python_phase2/requirements.txt`。
2.  **体验 Web**: 运行 FastAPI 示例，打开浏览器访问 `http://127.0.0.1:8000/docs`，你会惊叹于它自动生成的交互式文档。
3.  **体验数据**: 运行 Pandas 示例，感受如何用 3 行代码完成 Java 需要 50 行代码做的数据聚合。
4.  **下一步**: 尝试将这三者结合——写一个 API，接收用户上传的 Excel，用 Pandas 处理后返回结果。
