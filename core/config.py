# 从pydantic_settings模块导入BaseSettings基类，用于创建配置管理类
from pydantic_settings import BaseSettings


# 定义Settings配置类，继承自BaseSettings，支持从环境变量和.env文件读取配置
class Settings(BaseSettings):
    # 应用名称配置，默认值为“Edu Agent”
    APP_NAME: str = "Edu Agent"
    # 应用版本号配置，默认值为“v1.0”
    APP_VERSION: str = "v1.0"
    # 调试模式开关配置，默认启用
    DEBUG: bool = True
    # OpenAI API密钥配置，默认为空字符串，需从环境变量或.env文件读取
    OPENAI_API_KEY: str = ""
    # OpenAI API基础URL配置，默认使用阿里云DashScope兼容模式
    OPENAI_BASE_URL: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    # 使用的LLM模型名称配置，默认为“qwen-plus”
    LLM_MODEL: str = "qwen-plus"
    # LLM生成温度参数配置，控制输出随机性，默认0.2（较低，输出更确定）
    LLM_TEMPERATURE: float = 0.2
    # JWT密钥配置，用于签名和验证令牌，生产环境需替换
    JWT_SECRET: str = "replace-me-in-production"
    # JWT加密算法配置，默认使用HS256算法
    JWT_ALGORITHM: str = "HS256"
    # JWT令牌过期时间配置，单位为小时，默认24小时
    JWT_EXPIRE_HOURS: int = 24
    # MySQL数据库主机地址配置，默认为本地127.0.0.1
    MYSQL_HOST: str = "127.0.0.1"
    # MySQL数据库端口配置，默认为3306
    MYSQL_PORT: int = 3306
    # MySQL数据库用户名配置，默认为root
    MYSQL_USER: str = "root"
    # MySQL数据库密码配置，默认为1234
    MYSQL_PASSWORD: str = "980405"
    # MySQL数据库名称配置，默认为edu_agent_course
    MYSQL_DATABASE: str = "edu_agent_db1"
    # MySQL数据库字符集配置，默认为utf8mb4，支持emoji等字符
    MYSQL_CHARSET: str = "utf8mb4"
    MINERU_TOKEN: str = "eyJ0eXBlIjoiSldUIiwiYWxnIjoiSFM1MTIifQ.eyJqdGkiOiI1NzQwMDg3MCIsInJvbCI6IlJPTEVfUkVHSVNURVIiLCJpc3MiOiJPcGVuWExhYiIsImlhdCI6MTc4MzkxMDg0OCwiY2xpZW50SWQiOiJsa3pkeDU3bnZ5MjJqa3BxOXgydyIsInBob25lIjoiIiwib3BlbklkIjpudWxsLCJ1dWlkIjoiOTUzNjEzZDEtODc3My00NDIyLTg4YTctNmYxMDMwOTMxZGZmIiwiZW1haWwiOiIiLCJleHAiOjE3OTE2ODY4NDh9.BHZbB0TnXcUubRob2dlGZR2O4XCb7e4fA9YkwtqCiV7UTdQjj3EwxE-PC9vgiUbvT94vsTeIQHZQqBu6QrgUzA"
    # 模型配置字典，指定从.env文件读取配置，文件编码为UTF-8
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

# 创建Settings实例，作为全局配置对象供整个应用使用
settings = Settings()
