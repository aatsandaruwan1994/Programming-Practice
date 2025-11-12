c0 =int(input("Insert the number :"))

if c0 > 1 :
    step = 0

    while c0 != 1 :
        step += 1

        if c0 % 2 != 0:
            c0 = c0 * 3 + 1
        else :
            c0 = c0 // 2
        print (c0)
    print("step ="  ,step)

else:
    print("enter valid number")








