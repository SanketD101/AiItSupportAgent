from webbrowser import get

from app.graph.state import ITSupportState
from langchain_openai import ChatOpenAI
from app.graph.schema import TicketClassification
from dotenv import load_dotenv
from app.graph.schema import RetrievalEvaluation 
import json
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

from app.graph.vector_store import retrieve_document

def retrieve_knowedge(state: ITSupportState)->str:
    query = state['user_query']
    category = state['category']
    result = retrieve_document(query=query,category=category,k=3)
    document = []

    for doc,score in result:
        document.append({
        "content":doc.page_content, "score":score, "source":doc.metadata['source']})
    return {"retrieve_document":document}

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

retrieval_evaluation = llm.with_structured_output(RetrievalEvaluation)

def validate_retrieval(state : ITSupportState)->str:
    query = state['user_query']
    response = state['retrieved_documents']
    system_prompt = """
    You are an IT knowledge retrieval evaluator.

    Your task is to evaluate whether the retrieved documents
    contain useful information to answer the employee's query.

    Rules:
    1. Compare the employee query with the retrieved documents.
    2. Check whether the documents address the actual issue.
    3. Do not mark a document relevant just because it contains
    similar words.
    4. If the documents do not provide enough information,
    mark is_relevant as False.
    5. Return high, medium, or low confidence based on your
    evaluation.
    6. Explain your decision briefly in the reason field.
    """
    human_prompt = f"""
    Employee query:
    {query}

    Retrieved documents:
    {json.dumps(response, indent=2)}
    """
    retrieval_evaluation = llm.with_structured_output(RetrievalEvaluation)
    result = retrieval_evaluation.invoke([("system",system_prompt),("human",human_prompt)])
    return {"confidance":result.confidance,"is_relavent":result.is_relavent,"reason":result.reason}

def escalate_to_support(state : ITSupportState)->dict:
    query = state["user_query"]

    return {
        "generated_response": (
            "I couldn't find sufficient information in the IT "
            "knowledge base to answer your request reliably. "
            "Please contact IT support for further assistance. "
            f"Your reported issue: {query}"
        )
    }