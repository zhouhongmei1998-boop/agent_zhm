from langchain_mineru import MinerULoader

# 初始化客户端
loader = MinerULoader(
    source="./resources/small_ocr.pdf",
    mode="precision",
    ocr= True,
    token = "eyJ0eXBlIjoiSldUIiwiYWxnIjoiSFM1MTIifQ.eyJqdGkiOiI1NzQwMDg3MCIsInJvbCI6IlJPTEVfUkVHSVNURVIiLCJpc3MiOiJPcGVuWExhYiIsImlhdCI6MTc4MzkxMDg0OCwiY2xpZW50SWQiOiJsa3pkeDU3bnZ5MjJqa3BxOXgydyIsInBob25lIjoiIiwib3BlbklkIjpudWxsLCJ1dWlkIjoiOTUzNjEzZDEtODc3My00NDIyLTg4YTctNmYxMDMwOTMxZGZmIiwiZW1haWwiOiIiLCJleHAiOjE3OTE2ODY4NDh9.BHZbB0TnXcUubRob2dlGZR2O4XCb7e4fA9YkwtqCiV7UTdQjj3EwxE-PC9vgiUbvT94vsTeIQHZQqBu6QrgUzA"
)
# 解析文档，返回值直接是LangChain的 Document集合
docs = loader.load()

print(docs[0].metadata) # 元数据
print(docs[0].page_content) # 文档内容

# 写到本地看看
with open("./resources/output/r6.md", "w", encoding="utf-8") as f:
    f.write(docs[0].page_content)