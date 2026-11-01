from langgraph.graph import StateGraph,START,END
from app.graph.node import classify_ticket
from app.graph.edges import route_request
from app.graph.state import ITSupportState


def build_graph():
    graph = StateGraph(ITSupportState)
    graph.add_node("classify_ticket",classify_ticket)

    graph.add_edge(START, "classify_ticket")
    graph.add_conditional_edges("classify_ticket", route_request,
        {
            "retrieve_knowledge": END,
            "execute_tool": END,
            "human_approval": END,
            "generate_response": END
        }
    )
    return graph.compile()

app = build_graph()
