#take upto 5 inputs from user , ask use to enter 5 words
#store these 5 inputs in a array
#create a new list with words where length is greater than 3
#create a new list with just first letter of each word
#create another list where first letter of each word
#create another list where first letter is multiplied by 3 - ex


def get_words(no_of_times):
    words = []
    for count in range(no_of_times):
        word = input("Enter a word :")
        words.append(word)

    return words

def filter_words_by_length(words,min_length): 
    return [word for word in words if len(word) > min_length]

def get_first_letters(words):
    return [word[0] for word in words]

def get_first_letter_multiplied(words, count) :
    return[word[0] * count for word in words]

words = get_words(5)
print(filter_words_by_length(words, 3))
print(get_first_letters(words))
print(get_first_letter_multiplied(words, 3))
