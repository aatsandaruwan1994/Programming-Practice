import random
attempt = 5
number =random.randint(1,50)
print(number)

while attempt > 0:
    guess = int(input("Guess a number between 1 to 50 :"))
    attempt = attempt - 1 # attempt -= 1
    no_of_attempts = 5 - attempt
    
    if guess == number:
        print(f"You are correct! number is {number} and you took {no_of_attempts} attempts to guess")
        break
    elif guess > number:
        print("too high")
    elif guess < number :
        print("too low")
        
    
    if attempt == 0:
        print(f"no more attempts the secret number is {number} ")
        
    




