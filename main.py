# 从contextlib模块导入asynccontextmanager装饰器，用于创建异步上下文管理器

# 从fastapi模块导入FastAPI类，用于创建Web应用
from fastapi import FastAPI

# 从api.routes模块导入auth、chat、question路由模块
from api.routes import auth,chat
# 从core.config模块导入settings配置对象
from core.config import settings

# 创建FastAPI应用实例，设置应用名称、版本号和生命周期管理器
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
# 将认证路由注册到应用中
app.include_router(auth.router)
app.include_router(chat.router)

# 定义健康检查接口，GET请求路径为/api/health
@app.get("/api/health")
# 定义异步健康检查处理函数
async def health():
    # 返回应用状态和版本号
    return {"status": "ok", "version": settings.APP_VERSION}

# 启用项目
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8001,
        reload=settings.DEBUG,
    )

