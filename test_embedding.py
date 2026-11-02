from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embeddings = OpenAIEmbeddings(
    model=os.getenv("OPENAI_EMBEDDINGS_MODEL"),
    openai_api_key=os.getenv("OPENAI_API_KEY")
)
query = "How do I reset my password?"
query_embedding = embeddings.embed_query(query)

print("Embeddings model loaded successfully.")
print(len(query_embedding))
print(query_embedding[:8])