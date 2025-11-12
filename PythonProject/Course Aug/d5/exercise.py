#take numbers from user, user should be able to input numbers as much as he wants, when he enter the 0 break the loop.

numbers_list = []
total = 0

while True :    # becuase we don't know the limit
    number = int(input("Enter a numer :"))

    if number == 0:
        break

    numbers_list.append(number)

for num in numbers_list :
    total += num
print(total)
#or
#print(sum(numbers_list))


#print(help(numbers_list))
