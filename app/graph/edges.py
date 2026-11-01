from app.graph.state import ITSupportState


def route_request(state: ITSupportState) -> str:
    """
    Routes the IT support ticket based on its classification.
    """
    if state["requires_approval"]:
        return "human_approval"

    if state["requires_action"]:
        return "execute_tool"

    if state["requires_rag"]:
        return "retrieve_knowledge"

    return "generate_response"
