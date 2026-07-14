from langchain_core.messages import AIMessage, SystemMessage
from agent.base import BaseAgent
from agent.state import TeachingState
from langchain_core.runnables import RunnableConfig


SYSTEM_PROMPT = """你是一名答案解析专家。请先给出明确答案，再分步骤解释推理过程，最后列出评分要点。"""


class AnswerGenAgent(BaseAgent):
    def __init__(self):
        super().__init__("answer_gen", "答案解析")

    async def process(self, state: TeachingState, config: RunnableConfig | None = None) -> dict:
        response = await self.llm.ainvoke([SystemMessage(content=SYSTEM_PROMPT), *state["messages"]])
        return {"messages": [AIMessage(content=str(response.content))]}