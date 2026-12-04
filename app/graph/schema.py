from pydantic import BaseModel,Field
from typing import Literal


class TicketClassification(BaseModel):
    category: Literal[
        "outlook",
        "vpn",
        "computer",
        "greeting",
        "general"
    ]
    priority: Literal["low", "medium", "high", "critical"]
    intent: str = Field(description="The intent behind the support ticket.")
    requires_rag: bool = Field(description="Indicates if the ticket requires retrieval-augmented generation.")
    requires_action: bool = Field(description="Indicates if the ticket requires an action to be taken.")
    requires_approval: bool = Field(description="Indicates if the ticket requires approval for an action.")


class RetrievalEvaluation(BaseModel):
    confidence:Literal["low","high","medium"]
    is_relevent : bool
    reason :str