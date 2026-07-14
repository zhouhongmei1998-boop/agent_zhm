import os
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from dotenv import load_dotenv
load_dotenv()
dashscope_embeddings = DashScopeEmbeddings(
    model="text-embedding-v3",
    dashscope_api_key=os.getenv("OPENAI_API_KEY")
)
# 创建向量库
vectorstore = Chroma(
    collection_name="example_collection",
    embedding_function=dashscope_embeddings,
    persist_directory="./db/chroma_langchain_db",
)

# # 用户问题
# query = "茅台2025年的市盈率和市净率分别是多少"
# # 相似度检索
# results = vectorstore.search(
#     query=query,
#     search_type="similarity",
#     k = 5,
# )
#
# print(f"查询: {query}\n")
# for i, doc in enumerate(results):
#     print(f"结果 {i+1}: {doc.page_content}")
#     print(f"  元数据: {doc.metadata}")

# 用户问题
query = "茅台2025年的市盈率和市净率分别是多少"
# 相似度检索
results = vectorstore.similarity_search_with_relevance_scores(
    query=query,
    score_threshold=0.42,
    k = 5
)

# print(f"查询: {query}\n")
# for doc, score in results:
#     print(f"======文档: {doc.id}，得分：{score}=======")
#     print(f"内容: {doc.page_content}")
#     print(f"元数据: {doc.metadata}")

# 使用检索器检索
retriever = vectorstore.as_retriever(
    search_type="similarity",  # 检索类型: similarity, mmr, similarity_score_threshold
    search_kwargs={"k": 3}     # 返回top-3结果
)

retrieved_docs = retriever.invoke(query)

print(f"查询: {query}\n")
for i, doc in enumerate(retrieved_docs):
    print(f"文档 {i+1}: {doc.page_content}")