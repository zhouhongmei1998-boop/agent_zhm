from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from langgraph.constants import END, START
from langgraph.graph import MessagesState, StateGraph

from core.llm_factory import LLMFactory
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

# 初始化checkpointer
checkpointer = SqliteSaver(sqlite3.connect("checkpoint.db", check_same_thread=False))
# 自动建表
checkpointer.setup()

# 1.先初始化一个模型
llm = LLMFactory.get_llm()

# 2.定义LLM调用Node
def call_llm(state: MessagesState):
    # 调用llm，得到结果
    response = llm.invoke(state['messages'])
    # 更新state
    return {"messages": [response]}

# 3.创建Graph
graph_builder= StateGraph(MessagesState)
# 添加节点
graph_builder.add_node("llm", call_llm)

# 添加边
graph_builder.add_edge(START, "llm")
graph_builder.add_edge("llm", END)

# 编译
memory_graph = graph_builder.compile(checkpointer=checkpointer)

# 4.测试
# 依然要通过config中的thread_id来区分不同会话
config = {"configurable": {"thread_id": "1"}}
result = memory_graph.invoke(
    {"messages": [HumanMessage("你好，我是张三")]},
    config
)
result = memory_graph.invoke(
    {"messages": [HumanMessage("我是谁?")]},
    config
)
print(result)