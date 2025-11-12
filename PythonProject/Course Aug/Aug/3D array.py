three_dim_arr = [
    [['x' , 'y' , 'z'] , ['x' , 'y' , 'z'] ] ,
    [['x' , 'y' , 'z'] , ['x' , 'y' , 'z'] ] ,
    [['x' , 'y' , 'z'] , ['x' , 'y' , 'z'] ]

]

print(three_dim_arr[0][0][0])

for arr in  three_dim_arr:
    for elemnts in arr:
        for item in elemnts:
            print(item)