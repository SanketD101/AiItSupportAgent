from webbrowser import get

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

        3. requires_approval:
        True when the user requests an action that requires approval.

        4. For troubleshooting requests:
        requires_rag = True
        requires_action = False
        requires_approval = False

        5. For ticket status requests:
        requires_rag = False
        requires_action = True
        requires_approval = False

        6. For greetings:
        requires_rag = False
        requires_action = False
        requires_approval = False

        7. For requests to grant or modify permissions:
        requires_rag = False
        requires_action = True
        requires_approval = True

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
        "requires_approval": llm_response.requires_approval
    }

# KNOWLEDGE_BASE = "knowledge_base"

# def retrieve_knowledge(state: ITSupportState)->str:
#     """
#     Retrieves relevant knowledge from the knowledge base based on the user's query.
#     """
#     query = state['user_query']
#     documents = []
#     for filename in os.listdir(KNOWLEDGE_BASE):
#         file_path = os.path.join(KNOWLEDGE_BASE, filename)
#         # print(f"Checking file: {file_path}")

#         with open(file_path, 'r') as file:
#             content = file.read()
#         keywords = filename.replace('_', ' ').replace('.txt', '')
#         # print(f"Content of {filename}: {content[:100]}...")  # Print first 100 characters for brevity
#         if any(word in keywords for word in query.split()):
#             documents.append(content)
        
#     return {"retrieved_documents": documents}

def generate_response(state: ITSupportState) -> str:
    query = state["user_query"]

    documents = state.get("retrieved_documents", [])
    # print("Retrieved Documents:", documents)
    prompt = f"""
    You are an enterprise IT support assistant.

    Employee issue:
    {query}

    Relevant knowledge base information:
    {documents if documents else "No relevant documents found."}

    Provide a clear, step-by-step solution.

    Only use the provided knowledge.
    If the information is insufficient,
    recommend contacting IT support.
    """
    response = llm.invoke([("system","You are an enterprise IT support assistant."),("human",prompt)])
    return {"generated_response": response.content}