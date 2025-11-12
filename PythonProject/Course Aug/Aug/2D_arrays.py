two_dim_arr = [['x' , 'x' , 'x']
              ,['x' , 'x' , 'x']
              ,['x' , 'x' , 'x']]

print(two_dim_arr)

two_dim_arr[0] [1] = 'B'

print(two_dim_arr)

for item_array in two_dim_arr:
    for item in item_array:
        print(item)
