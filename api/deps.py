# 从fastapi模块导入Depends依赖注入工具和HTTPException异常类
from fastapi import Depends, HTTPException
# 从fastapi.security模块导入HTTP认证相关类
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
# 从jose模块导入JWT错误处理和JWT操作类
from jose import JWTError, jwt

# 从core.config模块导入配置对象
from core.config import settings
# 从data.repository模块导入根据用户ID获取用户的函数
from data.repository import get_user_by_id

# 创建HTTP Bearer认证安全方案实例
security = HTTPBearer()


# 定义异步依赖函数，用于验证当前用户是否为已认证的教师
# 参数credentials通过依赖注入自动获取HTTP Bearer令牌
async def require_teacher(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 尝试解析和验证JWT令牌
    try:
        # 解码JWT令牌，提取负载信息（包含用户ID等）
        payload = jwt.decode(credentials.credentials, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        # 根据令牌中的用户ID从数据库查询用户信息
        user = await get_user_by_id(payload["sub"])
        # 如果用户不存在，抛出401未授权异常
        if not user:
            raise HTTPException(401, "用户不存在")
        # 返回用户信息字典，包含用户ID和用户名
        return {"user_id": user["id"], "username": user["username"]}
    # 捕获JWT解析错误，说明令牌无效
    except JWTError as exc:
        # 抛出401未授权异常，并保留原始异常信息
        raise HTTPException(401, "无效令牌") from exc

_graph = None
async def get_graph():
    global _graph
    if _graph is None:
        from agent.builder import build_graph
        _graph = build_graph()
    return _graph