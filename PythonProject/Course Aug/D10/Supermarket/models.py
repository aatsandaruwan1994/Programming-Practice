from dataclasses import dataclasses
from datetime import datetime




class SuperMarketException(Exception):
    pass



@dataclass
class Product:
    product_id:str
    product_name: str
    quantity : int
    price : float
    
    def is_available(self)-> bool:
        return self.quantity > 0
    
    def add_quantity(self , amount :int )-> None:
        if amount < 0 :
            raise SuperMarketException ("Amount cannot be less than zero")
        self.quantity += amount
        
    def reduce_quantity(self , amount:int)-> None:
        if amount > self.quantity:
            raise SuperMarketException(f"Amount is greater than available quantity {self.quantity}")
        
@dataclass        
class Customer:
    customer_id : str
    customer_name : str
    email : str
    contact : str
    
@dataclass
class OrderItem :
    product_id: str
    product_name: str
    quantity: int
    unit_price: float

    def total_price(self)-> float:
        return self.quantity * self.unit_price

@dataclass
class Order :
    order_id : str
    customer_id : str
    customer_name : str
    order_items : List[OrderItem] = field(default_factory = list)
    created_at: datetime = field(default_factory=datetime.now)
    


    
