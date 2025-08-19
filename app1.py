import datetime
from datetime import datetime
import time
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import uvicorn

from ip import read_ips, save_ips

app = FastAPI(title="不使用模型的 API 示例",openapi_url=None,docs_url=None,redoc_url=None)

# 模拟数据库
items = [
    {"id": 1, "name": "物品1", "price": 10.99, "in_stock": True},
    {"id": 2, "name": "物品2", "price": 20.50, "in_stock": False}
]
origins = [
    "http://localhost:8888",
]
headers =  {
        "Access-Control-Allow-Origin": ",".join(origins),
        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE",
        "Access-Control-Allow-Headers": "Content-Type, Authorization",
}
successUrl = ['/','/items','/favicon.ico']
ips  = read_ips()
@app.middleware("http")
async def access_control_middleware(request: Request, call_next):
    # 获取客户端信息
    client_ip = request.client.host
    path = request.url.path
    method = request.method
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("获取到的地址",client_ip,path,method,timestamp)
    if client_ip in ips:
        return JSONResponse(
            status_code = 404,
            content={"detail": "不存在的地址，禁止访问"}
        )
    
    if path not in successUrl:
        pass
        # ips.append(client_ip)
        # save_ips(ips)
        # return JSONResponse(
        #     status_code = 404,
        #     content={"detail": "不存在的地址，禁止访问"}
        # )
    # 处理请求
    try:
        response = await call_next(request)
    except HTTPException as e:
        # 处理应用程序抛出的异常
        status_code = e.status_code
        detail = e.detail
        response = JSONResponse(status_code=status_code, content={"detail": detail})
    except Exception as e:
        # 处理未捕获的异常
        status_code = 500
        detail = "服务器内部错误"
        response = JSONResponse(status_code=status_code, content={"detail": detail})
    response.headers.update(headers)
    return response

@app.get("/")
def get_all_items():
    # 直接返回列表
    return "这个是NLP服务"

# GET 请求：返回所有物品
@app.get("/items")
def get_all_items():
    # 直接返回列表
    return items

# GET 请求：根据 ID 返回单个物品
@app.get("/items/{item_id}")
def get_item(item_id: int):
    # 查找物品
    item = next((item for item in items if item["id"] == item_id), None)
    if not item:
        # 返回错误响应
        raise HTTPException(status_code=404, detail="物品不存在")
    # 返回字典
    return item

# POST 请求：创建新物品
@app.post("/items")
def create_item(name: str, price: float, in_stock: bool = True):
    # 生成新 ID
    new_id = max(item["id"] for item in items) + 1 if items else 1
    # 创建新物品字典
    new_item = {
        "id": new_id,
        "name": name,
        "price": price,
        "in_stock": in_stock
    }
    items.append(new_item)
    # 返回新创建的物品
    return new_item

# POST 请求：更新物品（使用查询参数）
@app.post("/items/{item_id}/update")
def update_item(item_id: int, name: str = None, price: float = None):
    item = next((item for item in items if item["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="物品不存在")
    
    # 更新提供的字段
    if name:
        item["name"] = name
    if price is not None:
        item["price"] = price
    
    return item

if __name__ == "__main__":
    uvicorn.run("app1:app", host="0.0.0.0", port=8888, reload=True,headers=[("Server", "Default")])

    
