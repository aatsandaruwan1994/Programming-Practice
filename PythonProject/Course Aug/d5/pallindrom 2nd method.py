#word = "testtest"
#
# sliced_word = word[2:4]
# reversed_word = word [:: -2]     #[start :end :condition]
#
# print("word reversed - ", reversed_word)
# print(sliced_word)
word = input("insert a word :")
if word == word[::-1] :
    print("pallindrom")
else :
    print("not pallindrom")

