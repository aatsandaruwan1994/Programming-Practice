from operator import index


email = input("enter your email :")

def email_v(email):
    
    if '@' not in email :
        return False
    if email.index('@') == 0 or email.index('@') == len(email) -1 :
        
        return False
    print("email is valid")
       
    return True

email_v(email)          
          
