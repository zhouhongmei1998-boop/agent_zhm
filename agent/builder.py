from langgraph.constants import START, END
from langgraph.graph import StateGraph

from agent.answer_gen import AnswerGenAgent
from agent.chitchat import ChitchatAgent
from agent.state import TeachingState
from agent.supervisor import SupervisorAgent


def route_by_intent(state: TeachingState):
    intent_map = {
        "generate_answer": "answer_gen",
        "chitchat": "chitchat",
    }
    # 回答问题和批改agent
    return intent_map.get(state.get("intent",""),"chitchat")

def build_graph():
    # 图构建器
    workflow = StateGraph(TeachingState)
    # 添加节点
    workflow.add_node("supervisor",SupervisorAgent())
    workflow.add_node("answer_gen",AnswerGenAgent())
    workflow.add_node("chitchat", ChitchatAgent())

    # 添加边
    workflow.add_edge(START, "supervisor")
    workflow.add_conditional_edges(
        "supervisor",
        route_by_intent,
         {"answer_gen": "answer_gen", "chitchat": "chitchat"})
    workflow.add_edge("answer_gen",END)
    workflow.add_edge("chitchat",END)
    # 返回编译后的图
    return workflow.compile()