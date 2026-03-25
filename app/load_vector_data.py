from vector_db import add_products_to_vector_db

products = [
    {"id": 1, "name": "Laptop", "description": "Dell i5 laptop 16GB RAM"},
    {"id": 2, "name": "Gaming Mouse", "description": "RGB high speed mouse"},
    {"id": 3, "name": "Keyboard", "description": "Mechanical keyboard"},
]

add_products_to_vector_db(products)