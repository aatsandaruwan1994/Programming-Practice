class Student:
    
    def __init__(self, name , age , contact , course ):
        self.name = name
        self.age = age
        self.contact = contact
        self.course = course
        
    def study(self):
        print(f"{self.name} is studying")
        
student1 = Student("kamal" , 18 , 0771234567 , "maths")
student2 = Student("Nimal" , 20 , 0771234545 , "commerce")

student1.study()



pass 
