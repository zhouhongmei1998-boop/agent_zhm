import asyncio

from langchain_core.messages import HumanMessage

from agent.base import BaseAgent
from agent.state import TeachingState
from langchain_core.runnables import RunnableConfig

INTENT_PROMPT = """你是AI教学助手的意图识别模块。
请从以下标签中选择一个，只输出标签名称：
- generate_question：生成题目或练习
- generate_answer：生成题目答案、解析或评分标准
- course_design：设计课程、教案或教学大纲
- grade_homework：批改单份作业
- grade_exam：批改整份试卷
- chitchat：知识问答、概念解释或其他请求

用户输入：{input}"""

VALID_INTENTS = {
    "generate_question", "generate_answer", "course_design",
    "grade_homework", "grade_exam", "chitchat",
}


class SupervisorAgent(BaseAgent):
    def __init__(self):
        super().__init__("supervisor", "意图识别")

    async def process(self, state: TeachingState, config: RunnableConfig | None = None) -> dict:
        text = state["messages"][-1].content
        response = await self.llm.ainvoke(INTENT_PROMPT.format(input=text))
        intent = str(response.content).strip().lower()
        return {"intent": intent if intent in VALID_INTENTS else "chitchat"}


# 测试智能体的能力
if __name__ == '__main__':
    agent = SupervisorAgent()
    state = {"messages": [HumanMessage(content="帮我设计高一数学的课程")]}
    res = asyncio.run(agent.process(state))
    print(res)