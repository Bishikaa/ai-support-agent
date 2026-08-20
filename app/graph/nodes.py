from app.config import llm 
from app.graph.state import State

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

    




    