from database import engine, Base, SessionLocal
from models import Book, Policy, Orders, OrderItem

# title, author, genre, price (USD), stock, description
BOOKS = [
    ("Dune", "Frank Herbert", "Science Fiction", 18.99, 14,
     "Epic desert-planet saga of politics, ecology and prophecy on the planet Arrakis."),
    ("Emma", "Jane Austen", "Classic Fiction", 9.50, 22,
     "A witty novel about a clever young woman who meddles in the romances of her neighbors."),
    ("The Hobbit", "J.R.R. Tolkien", "Fantasy", 12.99, 0,
     "Bilbo Baggins is swept into an adventure to reclaim a dwarf kingdom from a dragon."),
    ("Sapiens", "Yuval Noah Harari", "Nonfiction", 16.75, 8,
     "A sweeping history of humankind, from early Homo sapiens to the modern age."),
    ("1984", "George Orwell", "Dystopian", 10.25, 0,
     "A chilling portrait of a totalitarian state that watches and controls every citizen."),
    ("The Silent Patient", "Alex Michaelides", "Thriller", 13.40, 6,
     "A woman shoots her husband and then never speaks again; a psychotherapist tries to find out why."),
    ("Project Hail Mary", "Andy Weir", "Science Fiction", 17.99, 0,
     "A lone astronaut must save Earth from an extinction-level threat with the help of an unlikely ally."),
    ("Pride and Prejudice", "Jane Austen", "Classic Fiction", 9.99, 11,
     "Elizabeth Bennet navigates class, family pressure and her first impressions of Mr. Darcy."),
    ("The Name of the Wind", "Patrick Rothfuss", "Fantasy", 15.50, 5,
     "A gifted young man recounts how he became the legendary figure known as Kvothe."),
    ("Atomic Habits", "James Clear", "Self-Help", 14.20, 19,
     "A practical guide to building good habits and breaking bad ones through small daily changes."),
    ("Gone Girl", "Gillian Flynn", "Thriller", 11.80, 3,
     "When his wife disappears on their anniversary, a man becomes the prime suspect."),
    ("A Brief History of Time", "Stephen Hawking", "Science", 13.60, 0,
     "An accessible tour of cosmology covering black holes, the Big Bang and the nature of time."),
]

# topic, content (2-3 sentences, specific numbers)
POLICIES = [
    ("returns",
     "Items can be returned within 30 days of delivery if they are unread and in their original condition, with the receipt or order number. "
     "Refunds go back to the original payment method within 5 to 7 business days after we receive the return. "
     "Return shipping is free for damaged or incorrect items, but other returns cost a flat $4.00 deducted from the refund."),
    ("shipping",
     "Standard shipping costs $3.00 within Phnom Penh and arrives in 1 to 3 business days, and $5.00 to other provinces, arriving in 3 to 6 business days. "
     "Orders over $25.00 ship free anywhere in Cambodia. "
     "Orders are processed within 1 business day and a tracking number is sent by email once the order ships."),
    ("hours",
     "Our online store accepts orders 24 hours a day, 7 days a week. "
     "Customer support is available Monday to Saturday from 9:00 AM to 6:00 PM and is closed on Sundays and public holidays. "
     "Messages sent outside those hours are answered the next business day."),
    ("payment",
     "We accept Visa, Mastercard, ABA Pay and cash on delivery. "
     "Cash on delivery is available for orders under $50.00 and carries a $1.00 handling fee. "
     "Card payments are charged securely when the order is placed."),
    ("gift cards",
     "Gift cards are sold in $10, $25, $50 and $100 amounts and never expire. "
     "A gift card balance can be combined with another payment method at checkout. "
     "Lost or stolen gift cards cannot be replaced, so keep the code in a safe place."),
]

# order_number, customer_phone, shipping_status, [(book title, quantity), ...]
ORDERS = [
    ("BK1001", "012345678", "shipped",    [("Dune", 1), ("Atomic Habits", 1)]),
    ("BK1002", "098765432", "processing", [("Emma", 2)]),
    ("BK1003", "012987654", "shipped",    [("The Silent Patient", 1), ("Gone Girl", 1), ("Sapiens", 1)]),
    ("BK1004", "085112233", "processing", [("Pride and Prejudice", 1)]),
    ("BK1005", "077654321", "shipped",    [("The Name of the Wind", 1)]),
    ("BK1006", "010203040", "processing", [("Dune", 2), ("Sapiens", 1)]),
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Clear seed tables so the script can be re-run safely (children first)
        db.query(OrderItem).delete()
        db.query(Orders).delete()
        db.query(Book).delete()
        db.query(Policy).delete()
        db.commit()

        for title, author, genre, price, stock, description in BOOKS:
            db.add(Book(title=title, author=author, genre=genre,
                        price=price, stock=stock, description=description))

        for topic, content in POLICIES:
            db.add(Policy(topic=topic, content=content))

        for order_number, phone, status, _ in ORDERS:
            db.add(Orders(order_number=order_number, customer_phone=phone,
                          shipping_status=status))

        db.commit()

        # Look up generated ids, then add the order items
        for order_number, _, _, items in ORDERS:
            order = db.query(Orders).filter(Orders.order_number == order_number).first()
            for title, quantity in items:
                book = db.query(Book).filter(Book.title == title).first()
                db.add(OrderItem(order_id=order.id, book_id=book.id, quantity=quantity))

        db.commit()
        print(f"Seeded {len(BOOKS)} books, {len(POLICIES)} policies, "
              f"{len(ORDERS)} orders.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
