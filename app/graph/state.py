from typing import TypedDict



class OrderDetails(TypedDict):
    product: str
    quantity: int
    name: str
    location: str
    number: str
    payment: str

class State(TypedDict) : 
    message : str 
    predicted_intent : str
    product_query: str
    final_response: str
    order_details: OrderDetails

    