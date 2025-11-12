
def NIC_valid (NIC):
    
    if len(NIC) != 10:
        return False
        
    if NIC[0:9].isdigit() and NIC[-1].upper() == 'V':
        return True
    
    return False

NIC = input("Enter your NIC :")

print(NIC_valid(NIC))
        
        
        
    