import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# 创建向量模型
dashscope_embeddings = DashScopeEmbeddings(
    model="text-embedding-v3",
    dashscope_api_key=os.getenv("OPENAI_API_KEY")
)

# 创建向量数据库
vectorstore = Chroma(
    collection_name="example_collection",
    embedding_function=dashscope_embeddings,
    persist_directory="./db/chroma_langchain_db"
)

# 创建文档加载器
loader = PyPDFLoader(
    "resources/贵州茅台研报.pdf",
    mode="page" # single \ page
)
docs = loader.load()
# 创建递归切分器
recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200,
    separators=["\n\n", "\n", "。"]  # 优先级从高到低
)
# 切分文档
chunks = recursive_splitter.split_documents(docs)

# 给文档添加id
ids = []
for i,chunk in enumerate(chunks):
    chunk.id = f"doc_{i+1}"
    chunk.metadata['id']=chunk.id
    ids.append(chunk.id)

# 删除旧文档
vectorstore.delete(ids)

# 添加新文档
vectorstore.add_documents(chunks)