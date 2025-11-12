#find the largest number in the list without using the max function

number_list = [10, 2 , 5 ,12 ,15 ,7 , 6 , 4 ]

if number_list :
    max_num = number_list [0]
    for num in number_list:
        if num > max_num:
            max_num = num
    print(f"the max num in the list is :" ,max_num)

else:
    print("the number list is empty")