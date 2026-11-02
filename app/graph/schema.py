from pydantic import BaseModel,Field
from typing import Literal


class TicketClassification(BaseModel):
    category: str = Field(description="The category of the support ticket.")
    priority: Literal["low", "medium", "high", "critical"]
    intent: str = Field(description="The intent behind the support ticket.")
    requires_rag: bool = Field(description="Indicates if the ticket requires retrieval-augmented generation.")
    requires_action: bool = Field(description="Indicates if the ticket requires an action to be taken.")
    requires_approval: bool = Field(description="Indicates if the ticket requires approval for an action.")