word= input("Enter word".upper()

final_word = ""
vowels = "AEIOU"

for letter in word:
    if letter in vowels:
        continue
    else:
        final_word+= letter

print(final_word)
