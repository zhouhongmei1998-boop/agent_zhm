from langchain_community.document_loaders import PyPDFLoader

# 加载PDF文件（整个文档作为一个Document）
loader = PyPDFLoader(
    "resources/贵州茅台研报.pdf",
    mode="page" # single \ page
)
docs = loader.load()

print(f"加载了 {len(docs)} 页")
print("-"*50)
print(f"第1页内容: {docs[0].page_content[:15800]}...")
print("-"*50)
print(f"元数据: {docs[0].metadata}")  # 包含 source, page 等信息