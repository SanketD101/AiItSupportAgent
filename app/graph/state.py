from typing import TypedDict
from typing import Annotated
from langgraph.graph import add_messages
from langchain_core.messages import AnyMessage


class ITSupportState(TypedDict):

    # Employee request
    user_query: str

    # Classification details
    category: str
    priority: str
    intent: str

    messages: Annotated[list[AnyMessage],add_messages]

    # Routing decisions
    requires_rag: bool
    requires_action: bool
    requires_approval: bool

    #validate retrival
    confidence:str
    is_relevent : bool
    reason :str


    # Knowledge retrieval
    retrieved_documents: list[str]

    # Action execution
    proposed_action: str
    approval_status: str

    # Final response 
    generated_response: str