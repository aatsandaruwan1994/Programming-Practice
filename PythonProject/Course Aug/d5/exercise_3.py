#rite a program to remove the duplicate and create a new list without the duplicates

list_with_dups = [ 2 , 2 , 5 , 4 , 5 , 7 , 6 , 3 , 8 , 6 , 7 , 10 , 15 ]

list_without_dups = []

for num in list_with_dups:
    if num not in list_without_dups:
        list_without_dups.append(num)

print("list without dups :" , list_without_dups)

#find the largest number in the list without using the max function




