from d7.stack_procedure import stack_list


class Stack:
    
    def __init__(self):   #cunstructor of the class
        self.stack_list = []   #giving an instance/object property
    def push(self , elem):
        self.stack_list.append(elem)
        
    def pop(self):
        if len(stack_list) > 0:
            val = stack_list[-1]
            del stack_list[-1]

            return val
        raise Exception("Stack list is empty")
        
stack1 = Stack()

stack1.push("aa")
stack1.push("bb")
stack1.push("cc")

stack2 = Stack()

stack2.push("tt")
stack2.push("hh")

        
        