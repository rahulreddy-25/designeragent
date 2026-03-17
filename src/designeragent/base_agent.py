from abc import ABC, abstractmethod
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

from designeragent.state import AgentState
from dotenv import load_dotenv

load_dotenv()


class BaseDesignerAgent(ABC):
    """
    Common base for all designer agents.
    Subclasses provide: system_prompt, tools list.
    """

    def __init__(self):
        self.llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
        self.tools = self.get_tools()
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    @abstractmethod
    def get_tools(self) -> list:
        """Return the list of LangChain tools for this agent."""
        pass

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent."""
        pass

    def agent_node(self, state: AgentState) -> AgentState:
        messages = [
            SystemMessage(content=self.get_system_prompt()),
            HumanMessage(content=state["user_input"]),
            *state["messages"],
        ]
        response = self.llm_with_tools.invoke(messages)
        return {"messages": [response]}

    def should_continue(self, state: AgentState) -> str:
        last = state["messages"][-1]
        if hasattr(last, "tool_calls") and last.tool_calls:
            return "tools"
        return END

    def build_graph(self):
        tool_node = ToolNode(self.tools)
        graph = StateGraph(AgentState)

        graph.add_node("agent", self.agent_node)
        graph.add_node("tools", tool_node)

        graph.set_entry_point("agent")
        graph.add_conditional_edges("agent", self.should_continue)
        graph.add_edge("tools", "agent")

        return graph.compile()

    def run(self, user_input: str) -> str:
        app = self.build_graph()
        result = app.invoke({
            "user_input": user_input,
            "messages": [],
            "diagram_type": "",
            "output_file": "",
        })
        last_msg = result["messages"][-1]
        return getattr(last_msg, "content", str(last_msg))