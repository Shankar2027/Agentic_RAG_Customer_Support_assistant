from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.nodes import retrieve, generate, human_escalation
from src.edges import decide_to_generate

def build_graph():
    workflow = StateGraph(AgentState)

    # Add the nodes
    workflow.add_node("retrieve", retrieve)
    workflow.add_node("generate", generate)
    workflow.add_node("human_escalation", human_escalation)

    # Set the entry point
    workflow.set_entry_point("retrieve")

    # Add the routing logic
    workflow.add_conditional_edges(
        "retrieve",
        decide_to_generate,
        {
            "generate": "generate",
            "escalate": "human_escalation"
        }
    )

    # End the graph after these nodes
    workflow.add_edge("generate", END)
    workflow.add_edge("human_escalation", END)

    return workflow.compile()