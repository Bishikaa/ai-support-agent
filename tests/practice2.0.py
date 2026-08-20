from typing import TypedDict
from langgraph.graph import StateGraph,END

class MyState():
    input : int
    square : int
    difference : int 
    sum :int 

def sqr_func(state):
    state["square"] = state["input"]**2 
    return state

def difference_func(state):
    state["difference"] = state["square"] - state["input"]
    return state

def sum_func(state):
    state["sum"] = state["difference"] - 3 
    return state

graph = StateGraph(MyState)
graph.add_node("sqr_node", sqr_func)
graph.add_node("diff_node", difference_func)
graph.add_node("sum_node", sum_func)
graph.set_entry_point("sqr_node")
graph.add_edge("sqr_node","diff_node")
graph.add_edge("diff_node", "sum_node")
graph.add_edge("sum_node", END)


app = graph.compile()

result = app.invoke({"input" : 2})
print(result)

