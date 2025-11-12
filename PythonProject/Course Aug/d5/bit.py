print(3 & 2)   #bitwise conjunction

print(3 | 4)  #bitwise disjunction

print(~11)    #bitwise negation

print(5 ^ 6)  #XOR or bitwise exclusive

print(3 << 2) #bits shifting
print(3 >> 2)
number_input =  int(input("enter a number"))

#print(number_input & 1) or
#print(number_input % 2 == 0)


if number_input & 1 :
    print(f"number is odd {number_input}")

else:
    print(f"number is even {number_input}")