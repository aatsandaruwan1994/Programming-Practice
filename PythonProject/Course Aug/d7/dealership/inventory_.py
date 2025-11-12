car_inventory = [{"car_id" : "001" , "model" : "camry" , "brand" : "toyota" , "manu_year" : "2026" , "price" : 45000} ,
                {"car_id" : "002" , "model" : "tundra" , "brand" : "toyota" , "manu_year" : "2026" , "price" : 75000}
                 ]

def view_inventory():
    for car in car_inventory:
        print(f"car ID : {car['car_id']}  car model{car['model']}  brand{car['brand']} manu_year{car['manu_year']} price{car['price']}")
        
def add_car(car):
    for item in car_inventory:
        if car['car_id'] == item['id']:
            raise Exception("duplicate car ID")
        car_inventory.append(car)
        

def search_car_by_id(car_id)  :
    for car in car_inventory:
        if car['car_id'] == car_id:
            return car
        
    return None    
# we should return all the cars available in our inventory which matches the passed model
def search_car_by_model(model):
    search_output = []
    for car in car_inventory:
        if car['model'] == model:
            search_output.append(car)
            
    return search_output  