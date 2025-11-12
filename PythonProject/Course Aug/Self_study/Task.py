# number = int(input("Enter a number : "))
# 
# if number % 2 == 0:
#     print("Number is even")
#     
# else :
#     print("Number is odd")

#     ******************************
# checknum = int(input("Enter a number :"))
# 
# if checknum > 0:
#     print("number is positive")
# elif checknum < 0 :
#     print("number is negative")
# else:
#     print("number is 0")
#     
#     ******************************
# multinumber = int(input("Enter a number :"))
# 
# for i in range (1 , 11):
#     print(multinumber , "x" , i ,"=" , multinumber * i )

# n = int(input("Enter a number :"))
# 
# total = 0
# 
# i= 1
# 
# while i <=n :
#     total = total + i 
#     i = i + 1 
#     
#     print("Total is : " , total)


# secret_number = 7  # you can change this
# guess = int(input("Guess the secret number: "))
# 
# while guess != secret_number:
#     if guess < secret_number:
#         print("Too low! Try again.")
#     else:
#         print("Too high! Try again.")
#     guess = int(input("Guess again: "))
# 
# print("🎉 Correct! You guessed the number.")

# i = 7 
# 
# while True:
#     i= int(input("Guess the number :"))
#     if i < 7: 
#         print("too low")
#     elif i > 7 :
#         print("too high")
#         
#     else :
#         print("Congrats!")
#         break
#     




# while True :
#     function = input("Enter the function + , - , / , * or q to quit:")
#     if function == "q":
#         print("Bye")
#         break
# 
#     num_1 = float(input("Enter 1st number :"))
#     num_2 = float(input("Enter 2nd number :"))
#     
#     if function == "+" :
#         print("result", "=" , num_1  + num_2)
#         
#     elif function == "-"  :
#         print("result", "=", num_1 - num_2)
#         
#     elif function == "/"  :
#         print("result", "=", num_1 / num_2)
#         
#     elif function == "*"  :
#         print("result", "=", num_1 * num_2)
#         
#     else :
#         print("invalid")
#


# history = []
# 
# while True :
#     function = input("Enter the function + , - , / , * or q to quit:")
#     if function == "q":
#         print("Bye")
#         break
# 
#     num_1 = float(input("Enter 1st number :"))
#     num_2 = float(input("Enter 2nd number :"))
# 
#     if function == "+" :
#         result = num_1 + num_2
#         
# 
#     elif function == "-"  :
#         result = num_1 - num_2
#         
# 
#     elif function == "*"  :
#         result = num_1 * num_2
#         
# 
#     elif function == "/"  :
#         result = num_1 / num_2
#         
# 
#     else :
#         print("invalid")
#         
#     print("result :" ,result)
#     history.append(result)
# print(history)
#         


# i = 7
# attempt = 5
# 
# 
# while attempt > 0 :
#     guess = int(input("enter a number :"))
#     
#     if guess < i:
#         print("too low")
#     elif guess > i:
#         print("too high")
#         
#     else:
#         print("congrats")
#         break
#     attempt -= 1
#     print("remaining attempt:" , attempt)
#     
# if attempt == 0 :
#     print("game over!  secret number is :" , i)


