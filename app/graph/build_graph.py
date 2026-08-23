from app.graph.nodes import first_node, price_lookup_node
from app.graph.state import State
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

graph = StateGraph(State)
graph.add_node("classify_intent", first_node)
graph.add_node("price_lookup", price_lookup_node)
graph.set_entry_point("classify_intent")
graph.add_edge("classify_intent", "price_lookup")
graph.add_edge("price_lookup", END)

memory = MemorySaver()
support_graph = graph.compile(checkpointer=memory)

# --- Quick manual test: simulate a 2-turn conversation ---
if __name__ == "__main__":
    thread_config = {"configurable": {"thread_id": "test_customer_1"}}

    # Turn 1
    result1 = support_graph.invoke(
        {"message": "how much is the pants", "predicted_intent": "", "product_query": "", "final_response": ""},
        config=thread_config
    )
    print("Turn 1:", result1)

    # Turn 2 — same thread_id, only sending the new message
    result2 = support_graph.invoke(
        {"message": "yes I'll take it"},
        config=thread_config
    )
    print("Turn 2:", result2)