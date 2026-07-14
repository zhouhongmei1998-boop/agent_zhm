from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader(
    "resources/贵州茅台研报.pdf",
    mode="page" # single \ page
)
docs = loader.load()

# 创建递归切分器
recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100,
    separators=["\n\n", "\n", "。"]  # 优先级从高到低
)

# 切分文档
chunks = recursive_splitter.split_documents(docs)

print(f"切分为 {len(chunks)} 个块:\n")
for i, split in enumerate(chunks):
    print(f"--- Chunk {i+1} ({len(split.page_content)}字符) ---")
    print(split.page_content)
    print()