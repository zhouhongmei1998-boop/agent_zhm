# 从datetime模块导入日期时间、时间差和时区处理类
from datetime import datetime, timedelta, timezone

# 从fastapi模块导入APIRouter路由器、HTTPException异常类和Depends依赖
from fastapi import APIRouter, HTTPException, Depends
# 从jose模块导入JWT操作类
from jose import jwt
# 导入认证依赖
from api.deps import require_teacher

# 从core.config模块导入配置对象
from core.config import settings
# 从data.repository模块导入用户验证函数
from data.repository import verify_user
# 从models.schemas模块导入登录请求和令牌响应数据模型
from models.schemas import LoginRequest, TokenResponse

# 创建认证路由器，设置路由前缀为/api/auth，标签为“基础认证（预置）”
router = APIRouter(prefix="/api/auth", tags=["基础认证（预置）"])


# 定义登录接口，POST请求路径为/login，响应模型为TokenResponse
@router.post("/login", response_model=TokenResponse)
# 定义异步登录处理函数，参数为登录请求数据
async def login(request: LoginRequest):
    # 调用verify_user函数验证用户名和密码，返回用户信息或None
    user = await verify_user(request.username, request.password)
    # 如果验证失败（用户不存在或密码错误），抛出401异常
    if not user:
        raise HTTPException(401, "用户名或密码错误")
    # 计算令牌过期时间：当前时间加上配置的过期小时数
    expires = datetime.now(timezone.utc) + timedelta(hours=settings.JWT_EXPIRE_HOURS)
    # 生成JWT令牌，包含用户ID和过期时间，使用配置的密钥和算法加密
    token = jwt.encode({"sub": user["id"], "exp": expires}, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
    # 返回包含访问令牌的响应对象
    return TokenResponse(access_token=token)


# 定义获取当前用户信息接口，GET请求路径为/me
@router.get("/me")
# 定义异步获取用户信息处理函数，参数通过require_teacher依赖获取已认证用户
async def get_me(user: dict = Depends(require_teacher)):
    # 返回当前用户的ID和用户名
    return {"user_id": user["user_id"], "username": user["username"]}
