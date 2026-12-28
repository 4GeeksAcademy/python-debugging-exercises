CAUSE = "Some products don't have the key discount, and the program expected it in all of them"


def final_price(product):
    discount = product.get("discount", 0)
    return product["price"] * (100 - discount) / 100


products = [
    {"name": "Notebook", "price": 10, "discount": 20},
    {"name": "Pen", "price": 1.5},
    {"name": "Atlas", "price": 30, "discount": 10},
]

for product in products:
    print(f"{product['name']}: {final_price(product):.2f}")
