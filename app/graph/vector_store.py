from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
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
    document = []
    for filename in os.listdir(KNOWLEDGE_BASE):
        if not filename.endswith(".txt"):
            continue
        with open(os.path.join(KNOWLEDGE_BASE, filename), "r", encoding="utf-8") as f:
            content = f.read()
            document.append(Document(page_content=content, metadata={"source": filename}))
    return document

def create_vector_store():
    documents = load_documents()

    vector_store = Chroma.from_documents(documents, embeddings, persist_directory=VECTOR_DB,collection_name="it_support_docs")
    return vector_store