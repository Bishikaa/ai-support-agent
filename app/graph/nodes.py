from app.config import llm 
from app.graph.state import State
from app.tools.product_tools import query_price

def first_node (state) -> State:

    INTENTS = [
    'cancel_order', 'change_order', 'change_shipping_address', 'check_cancellation_fee',
    'check_invoice', 'check_payment_methods', 'check_refund_policy', 'complaint',
    'contact_customer_service', 'contact_human_agent', 'create_account', 'delete_account',
    'delivery_options', 'delivery_period', 'edit_account', 'get_invoice', 'get_refund',
    'newsletter_subscription', 'payment_issue', 'place_order', 'recover_password',
    'registration_problems', 'review', 'set_up_shipping_address', 'switch_account',
    'track_order', 'track_refund','price_inquiry','provide_order_details','payment_confirmation'
]
    
    Customer_message = state["message"]

    prompt = f""" 
         Classify the customer message into these intents {",".join(INTENTS)}.
         Message : { Customer_message}
         Respond only with the intent name and nothing else.
"""
    
    response = llm.invoke(prompt)
    if isinstance(response.content, list):
        state["predicted_intent"] = response.content[0]["text"].strip()
    else:
        state["predicted_intent"] = response.content.strip()
        
    return state


def price_lookup_node(state) -> State:
    Customer_message = state["message"]

    extract_prompt = f"""
        Extract only the product name the customer is asking the price for.
        Respond with just the product name, nothing else.
        Message: {Customer_message}
"""
    extract_response = llm.invoke(extract_prompt)
    if isinstance(extract_response.content, list):
        product_query = extract_response.content[0]["text"].strip()
    else:
        product_query = extract_response.content.strip()

    state["product_query"] = product_query

    result = query_price(product_query)

    reply_prompt = f"""
        You are a friendly shop assistant. Based on this lookup result, write ONE short, warm reply.

        If status is "not_found": ask the customer to specify which product they mean.
        If status is "single_match": tell them the price and ask if they'd like to place an order.
        If status is "multiple_matches": list the matching product names and ask which one they mean.

        Lookup result: {result}
"""
    reply_response = llm.invoke(reply_prompt)
    if isinstance(reply_response.content, list):
        state["final_response"] = reply_response.content[0]["text"].strip()
    else:
        state["final_response"] = reply_response.content.strip()

    return state


# def order_collection_node(state):
    
    




    