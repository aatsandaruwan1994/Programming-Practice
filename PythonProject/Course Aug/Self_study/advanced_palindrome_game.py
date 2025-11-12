import random
import time

words = [
    "hello",
    "country",
    "level",
    "never odd or even",
    "madam",
    "racecar",
    "step on no pets",
    "python",
    "no lemon no melon"
]

score = 0
time_limit = 10

while True:
    
    word = random.choice(words)
    print("your word or sentence is :" , word)
    
    start_time = time.time()
    answer = input(f"is this palindrome?(yes/no or q to quit  you have {time_limit} seconds ")
    end_time = time.time()
    
    if answer =="q":
        print(f"Thanks! your score is :  {score}")
        break
    if end_time - start_time > time_limit:
        print("time is up, answer fast ")
        continue
    elif end_time - start_time < time_limit:  
        print("time is out")
        break   
    
    cleaned =word.replace(" " , "").lower()
    is_palindrome = cleaned == cleaned[::-1]
    
    if(is_palindrome and answer =="yes") or (not is_palindrome and answer == "no"):
        score += 1
        print("answer is correct !")
    else :
        print("answer is wrong" )
    
    
        
        