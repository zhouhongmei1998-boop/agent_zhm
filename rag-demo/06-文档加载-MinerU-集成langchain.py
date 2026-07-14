from dotenv import load_dotenv
from langchain_mineru import MinerULoader
load_dotenv()

# 初始化客户端
loader = MinerULoader(
    source="./resources/贵州茅台研报.pdf",
    mode="flash" # 可选: flash 、 precision
)
# 解析文档，返回值直接是LangChain的 Document集合
docs = loader.load()
print(docs[0].metadata) # 元数据
print(docs[0].page_content) # 文档内容

# 写到本地看看
with open("./resources/output/r5.md", "w", encoding="utf-8") as f:
    f.write(docs[0].page_content)