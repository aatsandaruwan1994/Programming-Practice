user_input = input("insert word to check : ")

letters = []

for letter in user_input:
    letters.append(letter)

letters_copy = letters[:]

letters.reverse()

if letters_copy == letters:
            print(f"This word is pallindrome -  , {user_input} ")

else:
            print(f"this word is not pallindrome -  , {user_input}")


