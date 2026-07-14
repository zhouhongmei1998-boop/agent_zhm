# 导入aiomysql库，用于异步操作MySQL数据库
import aiomysql

# 从core.config模块导入配置对象，包含数据库连接参数
from core.config import settings

# 模块级变量，存储数据库连接池实例，初始值为None
_pool: aiomysql.Pool | None = None


# 定义异步函数init_pool，用于初始化数据库连接池
async def init_pool() -> None:
    # 声明使用全局变量_pool
    global _pool
    # 如果连接池已存在，直接返回，避免重复创建
    if _pool is not None:
        return
    # 创建数据库连接池，设置最小1个、最大5个连接
    _pool = await aiomysql.create_pool(
        host=settings.MYSQL_HOST, port=settings.MYSQL_PORT,
        user=settings.MYSQL_USER, password=settings.MYSQL_PASSWORD,
        db=settings.MYSQL_DATABASE, charset=settings.MYSQL_CHARSET,
        autocommit=False, minsize=1, maxsize=5,
    )


# 定义异步函数close_pool，用于关闭数据库连接池并释放资源
async def close_pool() -> None:
    # 声明使用全局变量_pool
    global _pool
    # 如果连接池存在，执行关闭操作
    if _pool:
        # 调用close方法开始关闭过程
        _pool.close()
        # 等待所有连接关闭完成
        await _pool.wait_closed()
        # 将_pool置为None，标记连接池已关闭
        _pool = None


# 定义connection类，实现异步上下文管理器，用于从连接池获取和释放连接
class connection:
    # 初始化方法，创建实例时设置连接对象为None
    def __init__(self):
        self.conn = None

    # 异步上下文管理器进入方法，在获取连接时调用
    async def __aenter__(self):
        # 确保连接池已初始化
        await init_pool()
        # 从连接池获取一个连接并存储
        self.conn = await _pool.acquire()
        # 返回连接对象，供with语句使用
        return self.conn

    # 异步上下文管理器退出方法，在释放连接时调用
    async def __aexit__(self, exc_type, exc, tb):
        # 如果发生异常（exc_type不为None），回滚事务
        if exc_type:
            await self.conn.rollback()
        # 将连接归还给连接池
        _pool.release(self.conn)
