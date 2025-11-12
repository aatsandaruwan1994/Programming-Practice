numbers = [1 , 2 , 3 , 4 , 5 , 6 , 7 ]

# numbers_copy =numbers         dont do this
# numbers_copy[0] = 10


numbers_copy = numbers[:]
numbers_copy[0] = 10

print(numbers)
print(" numbers copy " , numbers_copy)