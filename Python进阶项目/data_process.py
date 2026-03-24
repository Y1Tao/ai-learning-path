import pandas as pd
import numpy as np

def main():
    print("--- 1. 创建 DataFrame (类似于数据库表或 Excel Sheet) ---")
    data = {
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Age": [24, 30, 22, 35],
        "Salary": [5000, 8000, 4500, 12000],
        "Department": ["HR", "IT", "Admin", "IT"]
    }
    df = pd.DataFrame(data)
    print("原始数据:")
    print(df)

    print("\n--- 2. 数据查询 (类似于 SQL SELECT) ---")
    # SQL: SELECT * FROM df WHERE Age > 25
    older_than_25 = df[df["Age"] > 25]
    print("年龄 > 25 的员工:")
    print(older_than_25)

    print("\n--- 3. 分组统计 (类似于 SQL GROUP BY) ---")
    # SQL: SELECT Department, AVG(Salary) FROM df GROUP BY Department
    avg_salary = df.groupby("Department")["Salary"].mean()
    print("各部门平均薪资:")
    print(avg_salary)

    print("\n--- 4. 数据操作 (新增列) ---")
    # 给每个人涨薪 10%
    df["New_Salary"] = df["Salary"] * 1.1
    print("涨薪后:")
    print(df)

    print("\n--- 5. 导出数据 ---")
    # df.to_csv("output.csv", index=False)
    # df.to_excel("output.xlsx", index=False)
    print("代码中已注释导出 CSV/Excel 的方法，非常简单。")

if __name__ == "__main__":
    main()
