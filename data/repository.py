# 导入hashlib模块，用于密码哈希加密
import hashlib
# 导入json模块，用于JSON序列化和反序列化
# 导入secrets模块，用于生成安全的随机令牌和密码盐
import secrets
# 从datetime模块导入日期时间和时区类
from datetime import datetime, timezone
# 从pathlib模块导入Path类，用于处理文件路径
from pathlib import Path

# 导入uuid模块，用于生成唯一标识符
# 导入aiomysql库，用于异步MySQL操作
import aiomysql

# 从data.mysql_store模块导入connection异步上下文管理器
from data.mysql_store import connection


# 定义now函数，返回当前UTC时间的ISO格式字符串（精确到秒）
def now() -> str:
    # 获取当前UTC时间，转换为ISO格式字符串，时间戳精度为秒
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# 定义hash_password函数，用于对密码进行加盐哈希处理
# 参数password为明文密码，salt为可选的盐值
def hash_password(password: str, salt: str | None = None) -> tuple[str, str]:
    # 如果未提供盐值，生成16字节的随机盐值并转换为十六进制字符串
    salt = salt or secrets.token_hex(16)
    # 使用PBKDF2-HMAC-SHA256算法对密码进行哈希，迭代120000次，结果转为十六进制字符串
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 120_000).hex()
    # 返回哈希值和盐值的元组
    return digest, salt


# 定义init_database异步函数，用于初始化数据库表结构和种子数据
async def init_database() -> None:
    # 获取mysql_schema.sql文件的绝对路径
    schema = Path(__file__).resolve().parents[1] / "mysql_schema.sql"
    # 使用connection上下文管理器获取数据库连接
    async with connection() as conn:
        # 创建游标对象
        async with conn.cursor() as cursor:
            # 读取SQL文件内容，按分号分割成多个语句，逐个执行
            for statement in schema.read_text(encoding="utf-8").split(";"):
                # 如果语句非空，执行该SQL语句
                if statement.strip():
                    await cursor.execute(statement)
        # 提交事务，确保表结构创建成功
        await conn.commit()
    # 调用seed_teacher函数，插入演示教师账户
    await seed_teacher()


# 定义seed_teacher异步函数，用于创建演示教师账户（如果不存在）
async def seed_teacher() -> None:
    # 检查是否已存在用户名为“teacher”的用户
    if await get_user_by_username("teacher"):
        # 如果已存在，直接返回，避免重复创建
        return
    # 为演示教师账户生成密码哈希和盐值
    password_hash, salt = hash_password("teacher123")
    # 获取当前UTC时间戳
    timestamp = now()
    # 使用connection上下文管理器获取数据库连接
    async with connection() as conn:
        # 创建游标对象
        async with conn.cursor() as cursor:
            # 执行插入语句，将演示教师账户信息插入users表
            await cursor.execute(
                "INSERT INTO users VALUES(%s,%s,%s,%s,%s,%s,%s)",
                # 插入的数据：用户ID、用户名、密码哈希、盐值、姓名、创建时间、更新时间
                ("teacher_demo", "teacher", password_hash, salt, "演示教师", timestamp, timestamp),
            )
        # 提交事务，确保数据插入成功
        await conn.commit()


# 定义get_user_by_username异步函数，根据用户名查询用户信息
async def get_user_by_username(username: str) -> dict | None:
    # 使用connection上下文管理器获取数据库连接
    async with connection() as conn:
        # 创建字典游标对象，查询结果以字典形式返回
        async with conn.cursor(aiomysql.DictCursor) as cursor:
            # 执行查询语句，根据用户名筛选用户
            await cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
            # 获取并返回单条查询结果
            return await cursor.fetchone()


# 定义get_user_by_id异步函数，根据用户ID查询用户信息
async def get_user_by_id(user_id: str) -> dict | None:
    # 使用connection上下文管理器获取数据库连接
    async with connection() as conn:
        # 创建字典游标对象，查询结果以字典形式返回
        async with conn.cursor(aiomysql.DictCursor) as cursor:
            # 执行查询语句，根据用户ID筛选用户
            await cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
            # 获取并返回单条查询结果
            return await cursor.fetchone()


# 定义verify_user异步函数，用于验证用户名和密码是否正确
async def verify_user(username: str, password: str) -> dict | None:
    # 根据用户名查询用户信息
    user = await get_user_by_username(username)
    # 如果用户不存在，返回None
    if not user:
        return None
    # 使用用户存储的盐值对输入的密码进行哈希处理
    digest, _ = hash_password(password, user["password_salt"])
    # 使用secrets.compare_digest安全地比较哈希值，防止时序攻击
    return user if secrets.compare_digest(digest, user["password_hash"]) else None
