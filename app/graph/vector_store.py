from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.graph.chunking import split_documents
from dotenv import load_dotenv
import os

load_dotenv()

KNOWLEDGE_BASE = "knowledge_base"

embeddings = OpenAIEmbeddings(
    model=os.getenv("OPENAI_EMBEDDINGS_MODEL"),
    api_key=os.getenv("OPENAI_API_KEY")
)

VECTOR_DB = 'chroma_db'

def load_documents():
    print("load doc")
    document = []
    for filename in os.listdir(KNOWLEDGE_BASE):
        if not filename.endswith(".txt"):
            continue
        with open(os.path.join(KNOWLEDGE_BASE, filename), "r", encoding="utf-8") as f:
            content = f.read()
            document.append(Document(page_content=content, metadata={"source": filename, "category":filename.replace(".txt","")}))
    return document

def create_vector_store():
    documents = load_documents()
    chunk = split_documents(documents)
    vector_store = Chroma.from_documents(chunk, embeddings, persist_directory=VECTOR_DB,collection_name="it_support_docs_new")
    return vector_store

def symantic_search(query,category, k=3):
    vector_store = Chroma(collection_name='it_support_docs_new',persist_directory=VECTOR_DB,embedding_function=embeddings)
    return vector_store.similarity_search_with_relevance_scores(query, k=k, filter={"category": category})
    # return vector_store.similarity_search_with_relevance_scores(query,k=k)

def retrieve_document(query, category, k=3):
    result = symantic_search(query=query,category=category,k=k)
    print("retrieve_doc===>")
    print(category,k)
    if result :
        print("category base search successfulll:")
        return result

    return symantic_search(query, category=None,k=k)
