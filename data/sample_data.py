from src.product import Product
from src.user import User


def load_products():

    products = {}

    product_data = [

        (1, "Gaming Laptop", "Electronics", 4.8),
        (2, "Wireless Mouse", "Electronics", 4.5),
        (3, "Mechanical Keyboard", "Electronics", 4.6),
        (4, "Smartphone", "Electronics", 4.7),
        (5, "Bluetooth Headphones", "Electronics", 4.4),

        (6, "T-Shirt", "Fashion", 4.1),
        (7, "Jeans", "Fashion", 4.3),
        (8, "Sneakers", "Fashion", 4.5),
        (9, "Jacket", "Fashion", 4.6),
        (10, "Watch", "Fashion", 4.4),

        (11, "Novel Book", "Books", 4.2),
        (12, "Data Structures Book", "Books", 4.8),
        (13, "Python Programming", "Books", 4.9),

        (14, "Office Chair", "Furniture", 4.5),
        (15, "Study Table", "Furniture", 4.4)
    ]

    for p in product_data:
        products[p[0]] = Product(*p)

    return products


def load_users():

    users = {}

    user = User(101, "Archu")

    user.purchase_history = [1, 3]
    user.search_history = ["Laptop", "Keyboard", "Mouse"]
    user.cart_items = [2]

    users[user.user_id] = user

    return users