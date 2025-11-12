from dealership import inventory_ , customers_ 

while True:
    print("""
            press 1 to show inventory
            press 2 to add a car
            press 3 to add a customer
            press 4 to add a purchase """)
    
    choice = int(input("Enter your choice"))
    
    if choice ==1 :
        inventory.view_inventory()
        
    if choice == 2:
        car_id = input("Enter car id :")
        model = input("Enter car model")
        brand = input("Enter car brand")
        manu_year = input("Enter car manufacture year ")
        price = float(input("Enter car price"))
        
        try :
            
            car = {
                "id" : car_id,
                "model" :model,
                "brand" : brand,
                "manu_year" : manu_year,
                "price": price
            }
            
            inventory.add_car(car)
        except Exception as e:
            print(e)
                
    if choice ==3 :
        
        customer_id = input("Enter customer id:")
        name = input("Enter customer name:")
        contact = input("Enter customer contact:")
        
        customer = {
            "id" : customer_id,
            "name" : name,
            "contact" : contact,
            "purchases" : []   
        }
        
        customers.add_customer(customer)
        
    if choice == 4:
        
        inventory.view_inventory()
        
        customer_id = input("Enter customer id:")
        car_id = input("Enter car id:")
        
        car = inventory.search_car_by_id(car_id)
        customers.add_customer_order(customer_id , car)