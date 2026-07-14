from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END, START
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage

# 1. 定义 State
class SimpleState(TypedDict):
    messages: Annotated[list, add_messages]
    intent: str

# 2. 定义节点
def classifier(state: SimpleState) -> dict:
    """分类节点：判断用户意图"""
    last_msg = state["messages"][-1].content
    if "你好" in last_msg or "hello" in last_msg.lower():
        return {"intent": "greet"}
    return {"intent": "default"}

def greeter(state: SimpleState) -> dict:
    """问候节点：返回友好问候"""
    return {"messages": [AIMessage(content="你好！我是 AI 助手，很高兴认识你！")]}


def helper(state: SimpleState) -> dict:
    """帮助节点：返回帮助信息"""
    return {"messages": [AIMessage(content="我可以帮你回答问题，请随时提问。")]}


# 3. 构建图
workflow = StateGraph(SimpleState)

# 添加节点
workflow.add_node("classifier", classifier)
workflow.add_node("greeter", greeter)
workflow.add_node("helper", helper)

# 添加边
workflow.add_edge(START, "classifier")
workflow.add_conditional_edges(
    "classifier",
    lambda state: "greeter" if state["intent"] == "greet" else "helper",
    {"greeter": "greeter", "helper": "helper"},
)
workflow.add_edge("greeter", END)
workflow.add_edge("helper", END)

# 编译
graph = workflow.compile()

# 4. 执行
result = graph.invoke({"messages": [HumanMessage(content="你好！")]})
print(result["messages"][-1].content)
# 输出: 你好！我是 AI 助手，很高兴认识你！

result = graph.invoke({"messages": [HumanMessage(content="今天天气怎么样？")]})
print(result["messages"][-1].content)
# 输出: 我可以帮你回答问题，请随时提问。