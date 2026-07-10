from typing import TypedDict 
from langgraph.graph import StateGraph, END 

class MyState(TypedDict):
    text: str
    shout: str 
    low: str

def shout_node(state : MyState) -> MyState:
    state["shout"] = state["text"].upper()
    return state

def lower_node(state):
    state["low"] = state["shout"].lower()
    return state


graph = StateGraph(MyState)
graph.add_node("shout", shout_node)
graph.add_node("low",lower_node)
graph.set_entry_point("shout")
graph.add_edge("shout","low")
graph.add_edge("low", END)

app = graph.compile()

result = app.invoke({"text" : "hello world" ,"shout" :"", "low" : ""})
print(result)

