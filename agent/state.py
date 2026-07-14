from typing import Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict,NotRequired


class TeachingState(TypedDict):
    """ 所有Agent共享的状态 """
    messages: Annotated[list[BaseMessage],add_messages]
    intent: NotRequired[str]
    task_data: NotRequired[str]