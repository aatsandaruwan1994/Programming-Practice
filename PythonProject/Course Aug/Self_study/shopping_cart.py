

items = {
    "apple": 2,
    "banana": 1,
    "milk": 3,
    "bread": 2
}

cart = []


print(f" this is the items we have now :" )
for item , price in items.items() :
        print(f"{item} - ${price}")

while True:
    selection = input(f"Please enter the items that you need to buy or to finish type 'done': ").lower()
    
    if selection == "done":
        break
    elif selection in items :
        cart.append(selection)
        print(f"{selection} added to cart")
    else:
        print("that item is not available")
print("items in your cart :" ,cart)        
    
    
