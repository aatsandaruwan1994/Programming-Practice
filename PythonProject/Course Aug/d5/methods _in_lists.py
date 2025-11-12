numbers = []

for i in range (20):
    numbers.append(i)

print("numbers after appending :" , numbers)

numbers.pop() #remove numbers from the end

print("list after using pop with no index :" , numbers)

numbers.pop(4)

print("list after using pop with no index :" , numbers)

numbers.remove(2) #remove 1st occurrence of 2

print("list after remove 1st occurrence of 2 :" , numbers)

if 13 in numbers :                #check item in the list
    print("yes number 13 is in the list")

##numbers.clear()  empty the list

