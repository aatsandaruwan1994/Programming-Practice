VAT_RATE = 0.18

def calculate_bill(cart_items):
    
    subtotal = 0
    for item in cart_items:
            subtotal +=item["product"]["price"]* item["quantity"]
        
    vat = subtotal * VAT_RATE
    
    return subtotal , vat




def checkout(cart_items):
    
    subtotal , vat = calculate_bill(cart_items)
    
    print(f"""final bill 
            subtotal - {subtotal}
            vat - {vat}
            total - {subtotal + vat}""")
    