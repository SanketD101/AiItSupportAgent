from typing import TypedDict


class ITSupportState(TypedDict):

    # Employee request
    user_query: str

    # Classification details
    category: str
    priority: str
    intent: str

    # Routing decisions
    requires_rag: bool
    requires_action: bool
    requires_approval: bool

    #validate retrival
    confidance:list[str]
    is_relavent : bool
    reason :str


    # Knowledge retrieval
    retrieved_documents: list[str]

    # Action execution
    proposed_action: str
    approval_status: str

    # Final response 
    generated_response: str