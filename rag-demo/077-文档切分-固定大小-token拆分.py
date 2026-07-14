from pypdf import PdfReader
from langchain_text_splitters import CharacterTextSplitter

loader = PdfReader(
    "resources/贵州茅台研报.pdf",
)
# 准备一段较长的文本
long_text = loader.pages[0].extract_text()
# 使用from_tiktoken_encoder，LangChain自带，无需额外安装tiktoken
token_splitter = CharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",    # token分词器编码名
    chunk_size=500,                # 每块最多1000 token
    chunk_overlap=100,              # 块之间重叠200字符
)
chunks = token_splitter.split_text(long_text)

print(f"原始文本长度: {len(long_text)} 字符")
print(f"切分为 {len(chunks)} 个块:\n")
for i, chunk in enumerate(chunks):
    print(f"--- Chunk {i+1} ({len(chunk)}字符) ---")
    print(chunk)
    print()