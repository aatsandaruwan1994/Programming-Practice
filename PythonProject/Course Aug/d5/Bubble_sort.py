#number swap
#a = 10
#b = 20
#a , b = b , a
#print(a)
#print(b)

unsorted_list = [ 9 , 10 , 3 , 5 , 8 , 25 , 60 , 4 ]

for j in range(len(unsorted_list)):

 for i in range(len(unsorted_list) -1 - j ): #access to the indexes in list , stopped at last index(by -1) and skip last index (by -j)
    if unsorted_list[i] > unsorted_list[i + 1] :
        unsorted_list[i] , unsorted_list[i + 1] = unsorted_list[i + 1] , unsorted_list[i]

print(unsorted_list)


