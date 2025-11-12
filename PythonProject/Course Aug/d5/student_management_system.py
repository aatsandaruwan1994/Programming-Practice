


#enter student name
#enter student age
#enter address
#Enter contact
students ={}

def add_student(student_id , name , age , address , contact):
    if student_id in students:
        print("Students ID is already exists")
    else:
        student = {
            "name": name,
            "age": age,
            "address" : address,
            "contact": contact,
            "marks"  : {"maths" : 20 ,  "science" : 50  , "history" :30 }

        }

    students[student_id] = student
    print(student)


def add_marks(student_id):


    if student_id in student_id:
        maths = int(input("Enter marks for maths - "))
        science = int(input("Enter marks for science - "))
        history = int(input("Enter marks for history - "))

        students[student_id]["maths"] = {
            "maths" : maths,
            "science" : science,
            "history" : history
        }

        print("marks added successfully")


def update_student_name(student_id, new_name):
    if student_id in students:
        students[student_id]["name"] = new_name

def show_marks(student_id):

    if student_id in students:
        if "marks" in students[student_id].keys():
            for key,val in students[student_id]["marks"].items():
                print(f"subject -  {key} marks  - {val}")
        else:
            print("no marks available for this student")
    else:
        print("no student found")


while True:
    print(""" student management system 
            =============================
            Press 1 to add a student
            Press 2 to update student name
            Press 3 to add marks
            Press 4 to show marks 
    """)

    choice = int(input("Enter choice"))

    if choice == 1:
        user_inputs = []
        for field in ["students ID" , "name" , "age" , "address" , "contact"]:
            user_input = input(f"Enter {field} :")
            user_inputs.append(user_input)

        student_id , name , age , address , contact = user_inputs #list unpacking
        add_student(student_id, name ,address, contact)
    if choice == 2:
            student_id = input("Enter student ID")
            new_name = input("Enter student name ")
            update_student_name(student_id , new_name)
    if choice == 3:
            student_id = input("Enter student ID")
            add_marks(student_id)

    if choice == 3:
            student_id = input("Enter student ID")
            add_marks(student_id)