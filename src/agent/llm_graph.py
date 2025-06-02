from agent.tools import available_tools
from agent.llm import create_llm
from langgraph.graph import MessagesState
class CustomState(MessagesState):
    """Расширенное состояние графа."""



llm = create_llm().bind_tools(available_tools)





