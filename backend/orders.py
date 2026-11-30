import re
from models import Orders, OrderItem
def extract_order_number(message):
    match = re.search(r"\bbk\d+\b", message, re.IGNORECASE)

    if match is None:
        return None

    return match.group().upper()


def find_order(db, order_number):
    order = db.query(Orders).filter(Orders.order_number == order_number).first()
    if not order:
        return None
    
    items_texts = [f"{item.book_title} x {item.quantity}" for item in order.order_items]
    items_text = ", ".join(items_texts)

    return f"Order {order_number}: Order Status:{order.shipping_status}. Items: {items_text}"
