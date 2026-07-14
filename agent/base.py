from abc import ABC, abstractmethod
from langchain_core.messages import AIMessage
from core.llm_factory import LLMFactory
from agent.state import TeachingState
from langchain_core.runnables import RunnableConfig

class BaseAgent(ABC):
    """所有教学Agent的统一抽象。"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.llm = LLMFactory.get_llm()

    @abstractmethod
    async def process(self, state: TeachingState, config: RunnableConfig | None = None) -> dict:
        """子类实现自己的业务逻辑。"""
        raise NotImplementedError

    async def __call__(self, state: TeachingState, config: RunnableConfig | None = None) -> dict:
        try:
            result = await self.process(state, config)
            return result
        except Exception as exc:
            return {"messages": [AIMessage(content=f"{self.description}暂时不可用：{exc}")]}