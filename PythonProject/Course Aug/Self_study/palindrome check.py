# word = input("Enter a word: ")
# 
# reverse_text = ""
# 
# for characters in word:
#     reverse_text = characters + reverse_text
#     print("reversed: " , reverse_text)


#********shorter********
# word =input("Enter a word:")
# print("reversed :" , word[::-1])



#******palindrome_check********


# word = input("Enter a word: ")
# 
# if word == word[ :: -1]:
#     print("Palindrome")
#     
# else:
#     print("not palindrome")
#     
    
# sentence = input("Enter a sentence: ")
# check = ""
# 
# for letters in sentence:
#     check = letters + check
# print("checked :" ,check)

# **********extracted version ******
# sentence = input("Enter a sentence: ")
# cleaned = sentence.replace(" ", "").lower() #convert into lower case
# 
# check = ""
# for letter in cleaned:
#     check = letter + check
# 
# if check == cleaned:
#     print("It's a palindrome! 🎉")
# else:
#     print("Not a palindrome.")

# *********** shorter version****
# sentence = input("Enter a sentence: ").replace(" ", "").lower()
# 
# print("It's a palindrome! 🎉" if sentence == sentence[::-1] else "Not a palindrome.")


