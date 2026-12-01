import re
from models import Orders
from fastapi import Depends
from authentication import current_user
def extract_order_number(message):
    match = re.search(r"\bbk\d+\b", message, re.IGNORECASE)

    if match is None:
        return None

    return match.group().upper()


def find_order(db, order_number, user_id: str):
    
    order = db.query(Orders).filter(Orders.order_number == order_number).first()
    if not order:
        return None
    
    if order.user_id != user_id:
        return "Order: Could not get order because order does not belong to the user(tell the user this)"
    items_texts = [f"{item.book_title} x {item.quantity}" for item in order.order_items]
    items_text = ", ".join(items_texts)

    return f"Order {order_number}: Order Status:{order.shipping_status}. Items: {items_text}"
