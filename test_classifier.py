from app.graph.node import classify_ticket

initial_state = {
    "user_query": "My computer is running slow and I need help fixing it.",
    }

print("in test_classifier.py")
result = classify_ticket(initial_state)
print("Classification Result:",result)