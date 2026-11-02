from app.graph.state import ITSupportState
import os

KNOWLEDGE_BASE = "knowledge_base"

def retrieve_knowledge(state: ITSupportState) -> ITSupportState:
    document = []
    """
    Retrieves relevant knowledge from the knowledge base based on the user's query.
    """
    query = state['user_query']
    # print(f"User query: {query}")
    for filename in os.listdir(KNOWLEDGE_BASE):
        keywords = filename.replace('_', ' ').replace('.txt', '')
        # print(f"Checking file: {query} with keywords: {keywords}")
        if any(word in keywords for word in query.split()):   
            with open(os.path.join(KNOWLEDGE_BASE, filename), 'r') as f:
                content = f.read()
                document.append({"content": content, "file_name": filename, "relevance_score": 0.9})
    
    return {"retrieved_documents": document}