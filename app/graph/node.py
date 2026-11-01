from app.graph.state import ITSupportState
from langchain_openai import ChatOpenAI
from app.graph.schema import TicketClassification
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model_name=os.getenv("OPENAI_MODEL"),
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
    max_tokens=1500,
)

classifier = llm.with_structured_output(TicketClassification)

def classify_ticket(state : ITSupportState) -> ITSupportState:
    # print(state['user_query'])
    """
    Classifies the IT support ticket based on the user's query.
    """
    system_prompt = """
        You are an enterprise IT support ticket classifier.

        Classify employee requests based on their intent.

        Rules:

        1. requires_rag:
        True when the user needs troubleshooting,
        instructions, guidance or IT knowledge.

        2. requires_action:
        True only when the user explicitly requests
        an operation involving an external system or
        wants information that requires a tool.

        3. For troubleshooting requests:
        requires_rag = True
        requires_action = False

        4. For ticket status requests:
        requires_rag = False
        requires_action = True

        5. For greetings:
        requires_rag = False
        requires_action = False

        6. For requests to grant or modify permissions:
        requires_rag = False
        requires_action = True

        Never execute any action.
        """
    # Placeholder logic for classification
    llm_response = classifier.invoke([("system",system_prompt),("human",state['user_query'])])
    # state['category'] = llm_response.category
    # state['priority'] = llm_response.priority   
    # state['intent'] = llm_response.intent
    # state['requires_rag'] = llm_response.requires_rag
    # state['requires_action'] = llm_response.requires_action
    return {
        "category": llm_response.category,
        "priority": llm_response.priority,
        "intent": llm_response.intent,
        "requires_rag": llm_response.requires_rag,
        "requires_action": llm_response.requires_action,
    }
