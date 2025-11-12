word = "abdc123"
for i in range(len(word)):
    print(i)
    print(word[i])
    
word_sliced = word[1:3]

print(word_sliced)

print(word.count("a"))
print(word.isdigit())
print(word.isalnum())
print(word.startswith("123"))
print(word.endswith("ab"))


    