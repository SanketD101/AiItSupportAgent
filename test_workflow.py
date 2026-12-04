from app.graph.workflow import app
from app.graph.node import generate_response
from app.graph.retriever import retrieve_knowledge
from app.graph.node import validate_retrieval

initial_state = {
    "user_query": "Can you check the status of my ticket INC10245?"}

# initial_state = {
#     "user_query": "My computer is running slow.","retrieved_documents":[ {
#             "content": "Computer Performance Troubleshooting Guide\n\n1. Restart your computer.\n2. Check Task Manager...",
#             "source": "computer.txt",
#             "score": 0.85
#         }]}
# # print(response)

# response = validate_retrieval(initial_state)
# print(response)

# response = retrieve_knowledge(initial_state)
# print("Knowledge Retrieval Response:",response)

# response = generate_response(initial_state)
# print("Generated Response:",response)

# response = retrieve_knowledge(initial_state)
# print("Knowledge Retrieval Response:",response)

result = app.invoke(initial_state)
print(result)