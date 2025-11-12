import random

from direct.dist.FreezeTool import python

words = ["hello" , "country" , "level" , "never odd or even"]
score = 0
while True:
    word = random.choice(words)
    print("your word or sentence is: " , word)
    
    answer = input("Is this palindrome ? (yes/no or q to quit) :").lower()
    
    if answer == "q":
        print("Thank you!" , "yor score is :  " , score )
        break
    cleaned = word.replace(" " , "").lower()
    is_palindrome = cleaned == cleaned[::-1]
    
    if(is_palindrome and answer == "yes") or (not is_palindrome and answer == "no"):
        print("You are correct")
        score += 1
    else :
        print("Wrong")
    