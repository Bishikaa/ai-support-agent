from app.graph.nodes import first_node,price_lookup_node
from app.graph.state import State
from langgraph.graph import StateGraph, END 

graph = StateGraph(State)
graph.add_node("classify_intent",first_node)
graph.add_node("price_lookup", price_lookup_node)
graph.set_entry_point("classify_intent")
graph.add_edge("classify_intent", "price_lookup")
graph.add_edge("price_lookup", END)

support_graph = graph.compile()

result = support_graph.invoke({"message": "what is the price of the shoes?"})
print(result)