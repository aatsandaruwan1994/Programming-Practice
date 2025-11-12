



book_names = ["science" , "maths" , "history" , "atomic habits" , "harry potter" ,"SILO"  ]

print(book_names)

print(book_names[0])

book_names[0] = "severance"

print("updated list" , book_names )

book_names[3] = book_names[5]

print("updated list assigning 5th index to 3rd index " , book_names)

del book_names[0]   #delete 1st element in book names

print("after deleting 1st element" , book_names)

print("length of the list " , len(book_names))

book_names.append("IT")

book_names.insert(0 , "Madol doowa")

print("list after appending" , book_names )

print(book_names[-1])  #starting from end
print(book_names[-2])

for book_name in book_names:
    print(book_name)



