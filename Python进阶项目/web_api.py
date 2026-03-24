from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# 1. 初始化应用 (类似于 Spring Boot 的 @SpringBootApplication)
app = FastAPI(title="Python 学习演示 API")

# 2. 定义数据模型 (类似于 Java Bean / DTO)
# Pydantic 会自动做类型校验，不用写 getter/setter
class User(BaseModel):
    id: Optional[int] = None
    name: str
    age: int
    email: str

# 模拟数据库
fake_db = []

# 3. 定义路由 (类似于 Spring MVC 的 @GetMapping, @PostMapping)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.post("/users/", response_model=User)
def create_user(user: User):
    """创建用户"""
    user.id = len(fake_db) + 1
    fake_db.append(user)
    return user

@app.get("/users/", response_model=List[User])
def get_users():
    """获取所有用户"""
    return fake_db

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    """根据ID获取用户"""
    # Python 的列表过滤
    # Java Stream: fake_db.stream().filter(u -> u.id == userId).findFirst()
    found_user = next((u for u in fake_db if u.id == user_id), None)
    
    if found_user is None:
        # 抛出异常，FastAPI 会自动转换为 404 响应
        raise HTTPException(status_code=404, detail="User not found")
    return found_user

# 启动方式：
# 在终端运行: uvicorn web_api:app --reload
