from app.graph.workflow import app
from app.graph.node import generate_response
from app.graph.retriever import retrieve_knowledge

# initial_state = {
#     "user_query": "Hello, how are you?"}

initial_state = {
    "user_query": "my computer is running slow and I need help fixing it."}

response = app.invoke(initial_state)
print("Workflow Response:")
print(response)

# response = retrieve_knowledge(initial_state)
# print("Knowledge Retrieval Response:",response)

# response = generate_response(initial_state)
# print("Generated Response:",response)

# response = retrieve_knowledge(initial_state)
# print("Knowledge Retrieval Response:",response)