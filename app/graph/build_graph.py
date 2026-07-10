from app.graph.nodes import first_node
from app.graph.state import State
from langgraph.graph import StateGraph, END 

graph = StateGraph(State)
graph.add_node("classify_intent", first_node)
graph.set_entry_point("classify_intent")
graph.add_edge("classify_intent", END)

support_graph = graph.compile()

result = support_graph.invoke({"message": "I want refund.", "predicted_intent": ""})
print(result)