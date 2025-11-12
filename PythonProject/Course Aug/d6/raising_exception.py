
age= int(input("Enter your age: "))
def check_age(age):

    if age < 0:
        raise ValueError("Age cannet be less than 0")

print(f"Your age is {age}")

def division(num1, num2):
    print(num1 , num2 )

try:
    division(5 , 0)

except ZeroDivisionError as e:
    print(e)
try:
    age = int(input("Enter your age :"))
    check_age(age)

except ValueError as e :
    print(e)

