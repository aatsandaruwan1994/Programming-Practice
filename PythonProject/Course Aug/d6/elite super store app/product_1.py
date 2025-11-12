products = [{"id": "123", "name": "Milk powder", "price": 450},
            {"id": "456", "name": "Apple", "price": "600"}]


def view_products():
    for product in products:
        print(f"ID- {product['id']} Name - {product['name']} price - {product['price']}")


def add_product(product_id, name, price):
    for product in products:
        if product_id == product['id']:
            return "product id already exists"
    products.append({"id": product_id , "name" : name , "price" : price})

    return"added successfully"

def find_product_by_id(product_id):

    for product  in products:
        if product_id == product['id']:
            return product
        return None

if __name__ == '__main__':
        view_products()
        add_product("999" , "apple" , "200")
        view_products()

        print(find_product_by_id("123"))