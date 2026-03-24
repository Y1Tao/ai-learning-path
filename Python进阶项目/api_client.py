import requests

def main():
    print("--- 发送 HTTP GET 请求 ---")
    # 模拟调用 GitHub API
    url = "https://api.github.com/events"
    
    try:
        # Java: 需要配置 HttpClient, Request, 处理 Response...
        # Python: 一行代码
        response = requests.get(url)
        
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            # 自动解析 JSON
            events = response.json()
            print(f"获取到了 {len(events)} 个事件")
            if len(events) > 0:
                print(f"第一个事件类型: {events[0]['type']}")
        else:
            print("请求失败")

    except Exception as e:
        print(f"发生错误: {e}")

    print("\n--- 发送 HTTP POST 请求 (模拟) ---")
    post_url = "https://httpbin.org/post"
    payload = {"key": "value", "user": "Trae"}
    
    # 自动处理 Content-Type: application/json
    r = requests.post(post_url, json=payload)
    print(f"POST 响应: {r.status_code}")
    print(r.text) # 打印原始响应体

if __name__ == "__main__":
    main()
