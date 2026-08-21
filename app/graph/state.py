from typing import TypedDict

class State(TypedDict) : 
    message : str 
    predicted_intent : str
    product_query: str
    final_response: str