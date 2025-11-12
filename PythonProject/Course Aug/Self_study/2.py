
# input1 = int(input("Enter your first number :"))
# input2 = int(input("Enter your second number :"))
#
# def num_multiply( input1 , input2):
#     result = input1 * input2
#     print(result)
#
# num_multiply(input1 , input2)


# def greet(name):
#     print("hello ",(name))
# 
# name="aa"
# greet(name)

# word = input("Enter a word : ")
# def count_letters(word):
#     return len(word)
#     
# print(count_letters(word))


number = int(input("Enter a number :"))

def num_check(number):
    if number >= 0:
        print("number is positive")
        return True
    else:
        print("number is negative")
        return False
    
num_check(number)