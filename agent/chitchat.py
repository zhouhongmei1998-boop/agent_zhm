from langchain_core.messages import AIMessage, SystemMessage
from agent.base import BaseAgent
from agent.state import TeachingState
from langchain_core.runnables import RunnableConfig


SYSTEM_PROMPT = """你是一名耐心的教学助教。回答知识问题时给出定义、最小示例和常见错误。"""


class ChitchatAgent(BaseAgent):
    def __init__(self):
        super().__init__("chitchat", "教学问答")

    async def process(self, state: TeachingState, config: RunnableConfig | None = None) -> dict:
        response = await self.llm.ainvoke([SystemMessage(content=SYSTEM_PROMPT), *state["messages"]])
        return {"messages": [AIMessage(content=str(response.content))]}