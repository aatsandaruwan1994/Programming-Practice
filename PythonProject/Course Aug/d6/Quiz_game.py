
import random


questions = {
        1: {"question" : "who is the president of sri lanka" , "answer" : "Anura"} ,
        2: {"question" : "who is the CEO of meta" , "answer" : "Mark Z"} ,
        3: {"question" : "who is the President of  " , "answer" : "Trump"} ,
        4: {"question" : "who is the   " , "answer" : ""}
}

while True:

    question_ids = [x for x in questions.keys]
    choice = random.choice(question_ids)

    user_answer = input(questions[choice]["question"])

    if user_answer == questions[choice]["answer"]:
        print(f"your answer is correct {questions[choice]['answer']}")
    else:
        print("your answer is incorrect")
        break
    