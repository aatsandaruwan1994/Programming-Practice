try:

    integer_input = int(input("Enter an integer  : "))
    #print("adada" + integer_input)

except Exception as e:
    print("error occured"  , e)

else:
    print("No exception occured")

finally:
    print("Executed no matter what")