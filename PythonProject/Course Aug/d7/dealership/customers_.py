customers = [ {"customer_id" : "001" , "name" : "supun" , "contact" : "0771236547" , 
               "purchases" : [{"id" : "001" , "model" : "camry" , "brand" : "toyota" , "manu_year" : "2026" , "price" : 45000} ]},
            {"customer_id" : "002" , "name" : "amal" , "contact" : "0771777547" , 
             "purchases" : [{"id" : "002" , "model" : "tundra" , "brand" : "toyota" , "manu_year" : "2026" , "price" : 75000}]}
       
            ]


def add_customer(customer):
    for customer in customers:
        if customer['customer_id'] == customer['customer_id']:
            raise Exception("duplicate customer ID")

    if 'customer_id ' in customer:
        customer.append(customer)


def get_customer_by_id(customer_id):
    for customer in customers:
        if customer['customer_id'] == customer_id:
            return customer

    return None    


def add_customer_order(car , id):
    if get_customer_by_id(id) is None:
        raise Exception("customer not found")
    
    for customer in customers:
        if customer['id'] == id:
            customer['purchases'].append(car)
