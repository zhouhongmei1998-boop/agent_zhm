# 从pydantic模块导入BaseModel基类和Field字段验证工具
from pydantic import BaseModel, Field


# 定义LoginRequest数据模型，用于验证登录请求的数据格式
class LoginRequest(BaseModel):
    # 用户名字段，字符串类型
    username: str
    # 密码字段，字符串类型
    password: str


# 定义TokenResponse数据模型，用于返回JWT令牌的响应格式
class TokenResponse(BaseModel):
    # 访问令牌字段，字符串类型
    access_token: str
    # 令牌类型字段，默认值为“bearer”
    token_type: str = "bearer"


# 定义ChatRequest数据模型，用于验证聊天请求的数据格式
class ChatRequest(BaseModel):
    # 消息字段，必填，最小长度1，最大长度2000
    message: str = Field(..., min_length=1, max_length=2000)
    # 会话ID字段，可选，用于续聊已有会话
    thread_id: str | None = None


# 定义ChatResponse数据模型，用于返回聊天响应的格式
class ChatResponse(BaseModel):
    # 聊天内容字段，字符串类型
    content: str
    # 意图标签
    intent: str

# 定义QuestionSetCreate数据模型，用于验证创建题集请求的数据格式
class QuestionSetCreate(BaseModel):
    # 题集标题字段，必填，最小长度1，最大长度120
    title: str = Field(..., min_length=1, max_length=120)
    # 学科字段，默认值为”Python”
    subject: str = “Python”
    # 主题字段，默认值为空字符串
    topic: str = “”
    # 题目列表字段，默认为空列表，使用default_factory确保每次创建新列表
    questions: list[dict] = Field(default_factory=list)


# 定义KnowledgeDocumentResponse数据模型，用于返回知识库文档信息的格式
class KnowledgeDocumentResponse(BaseModel):
    # 文档唯一标识
    source_id: str
    # 原始文件名
    filename: str
    # 所属课程
    subject: str
    # 文件类型
    file_type: str
    # 文件大小
    file_size: int
    # 解析方式
    parser: str
    # 是否启用OCR
    ocr_enabled: bool
    # 知识片段数量
    chunk_count: int
    # 创建时间
    uploaded_at: str


# 定义KnowledgeDocumentListResponse数据模型，用于返回知识库文档列表的格式
class KnowledgeDocumentListResponse(BaseModel):
    # 文档列表
    items: list[KnowledgeDocumentResponse]
