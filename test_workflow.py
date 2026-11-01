from app.graph.workflow import app

initial_state = {
    "user_query": "My computer is running slow and I need help fixing it.", "requires_approval": True }

response = app.invoke(initial_state)
print("Workflow Response:")
print(response)