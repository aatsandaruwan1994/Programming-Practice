from unicodedata import category

cart_items = [{"product" : {"id": "123", "name": "Milk powder", "price": 450} , "quantity" : 2} ,

              {"product" : {"id": "456", "name": "Apple", "price": 600} , "quantity" :5}]


def add_to_cart(product,quantity):
    cart_items.append({"product": product , "quantity": quantity})

def remove_items(product_id):
    global cart_items
    new_items = []
    for cart_item in cart_items:
        if product_id != cart_item['product']['id']:
            new_items.append(cart_item)

    cart_items = new_items

def view_car():
    for item in cart_items:
        print(f"product name - {item['product']['name']} price"
              f"-{item['product']['price']}"
              f"quantity- {item['quantity']}")