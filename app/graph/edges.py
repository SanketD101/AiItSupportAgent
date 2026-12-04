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


def route_after_validation(state:ITSupportState)->str :
    """route to the generate output base on condition"""
    if state['is_relevent']==True :
        return "generate_response"
    return "escalate_to_support"