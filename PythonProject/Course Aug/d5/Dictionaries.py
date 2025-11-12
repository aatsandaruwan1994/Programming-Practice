student = {"name" : "Kalana " ,
           "Age"  : 30 ,
           "Address" : "gampaha",
           "school"  : "BC" ,
           "contact" : ["0779578452" , "0714589634"]
           } #keys have to be unique

if "aaa" in student:
    print(student["aaa"]) # safely check the key

for key in student.keys():  #accessing all the keys in a dic
    print(key)
for val in student.values(): #accessing all the values in a dic
    print(val)


#del student["age"] #deleting a key in dic
for key,val in student.items():
    print(f"key is {key} val is {val}")


print(student.get("test" , "aaa"))
print(student["name"])

student["married_status"]= "yes" #addimg a key to the dictionary
student["contact"].append("0742568745")

student ["name"] = "test"
print(student)