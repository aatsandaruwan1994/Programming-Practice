# numbers = []
#
# for i in range(1,11):
#     numbers.append(i)
#
#     print(numbers)

numbers = [ i for i in range ( 1 , 11)]

print(numbers)

numbers = [ i * 2 for i in range ( 1 , 11)]
print(numbers)

word = "test"

word_arr = [word for i in range (10)]

print(word_arr)

numbers_divisible_by_3 = [i for i in range(100) if i % 3 == 0 ]

print(numbers_divisible_by_3)
