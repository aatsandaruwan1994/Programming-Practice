def summation(a , b):
    return a + b

def subtraction(a , b):
    return a - b

def multiply(a , b):
    return a * b

def division(a , b):
    return a / b

a = int(input("Enter your first number :"))
operator = input("Enter operator :")
b =int(input("Enter your second number :"))

if operator == "+":
   result = summation( a , b)
print(result)

