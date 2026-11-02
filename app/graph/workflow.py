from langgraph.graph import StateGraph,START,END
from app.graph.node import classify_ticket
from app.graph.edges import route_request
from app.graph.state import ITSupportState
from app.graph.node import generate_response
from app.graph.retriever import retrieve_knowledge


def build_graph():
    graph = StateGraph(ITSupportState)
    graph.add_node("classify_ticket",classify_ticket)
    graph.add_node("retrieve_knowledge",retrieve_knowledge)
    graph.add_node("generate_response",generate_response)   

    graph.add_edge(START, "classify_ticket")
    graph.add_conditional_edges("classify_ticket", route_request,
        {
            "retrieve_knowledge": "retrieve_knowledge",
            "execute_tool": END,
            "human_approval": END,
            "generate_response": "generate_response"
        }
    )
    graph.add_edge("retrieve_knowledge", "generate_response")
    graph.add_edge("generate_response", END)

    return graph.compile()

app = build_graph()
