try:

    integer_input = int(input("Enter an integer  : "))
    print("adada" + integer_input)

except ValueError:
    print("ValueError occured" )

except TypeError :
    print("Type Error occured")


#or
#try:

    #integer_input = int(input("Enter an integer  : "))
    #print("adada" + integer_input)

#except (ValueError , ValueError):
    #print("ValueError occured" )