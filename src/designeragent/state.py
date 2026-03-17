from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    user_input: str
    messages: Annotated[list, add_messages]
    diagram_type: str        # "flowchart", "sequence", "er", etc.
    output_file: str         # path to saved output