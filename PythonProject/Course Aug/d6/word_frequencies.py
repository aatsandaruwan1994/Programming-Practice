words = []
frequencies = {}
while True :

    word = input("Enter words or press 1 to exit :")


    if word == "1":
        break
    words.append(word)


for word in words:
   if word not in frequencies.keys():
       frequencies[word] = 1

   else:
       frequencies[word] +=1

print(frequencies)       