class Stack : # first letter of a class must be a Capital letter 
    
    def __init__(self): #constructor of the class
        self.__stack_list = []  # giving an instance property 


    def push(self,elem):
        self.__stack_list.append(elem)


    def pop(self):
        if len(self.__stack_list) > 0:
            val = self.__stack_list[-1]
            del self.__stack_list[-1]
            return val

        raise Exception("Stack is Empty")
    
    
class CountingStack(Stack):
    def __init__(self):
        Stack.__init__(self)
        self.__count__ = 0
    
    def pop(self):
        self.__count += 1
        val = Stack.pop(self)
        return val
        
counting_stack = CountingStack()

book_stack = Stack()
Stack.push(book_stack,"test")



book_stack = Stack()
book_stack.push("Madolduwa")
book_stack.push("Village by the sea")
book_stack.push("Magulkaama")


        