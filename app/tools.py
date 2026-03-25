products = [
    {"name": "Laptop", "stock": 5},
    {"name": "Gaming Mouse", "stock": 2},
    {"name": "Keyboard", "stock": 10},
]

def get_all_products():
    return [p["name"] for p in products]

def get_low_stock():
    return [p["name"] for p in products if p["stock"] < 5]

def check_stock(query):
    query = query.lower()

    for p in products:
        if p["name"].lower() in query:
            return f"{p['name']} stock: {p['stock']}"

    return "Product not found"