
odd_counter = 0
even_counter = 0

for num in range (0 , 101 ) :
    if num % 2 == 0 :
       even_counter += 1
    elif num % 2 != 0:
        odd_counter += 1

print(f"Number of even numbers : {even_counter}")
print(f"Number of odd numbers : {odd_counter}")

