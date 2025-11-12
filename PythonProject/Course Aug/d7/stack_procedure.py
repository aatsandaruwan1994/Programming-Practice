
#last in first out

stack_list = []

def push (elem):
    stack_list.append(elem)
    
    
    
    
def pop ():
    #value should be the last element
    if len(stack_list) > 0:
        val = stack_list[-1]
        del stack_list[-1]
    
        return val
    raise Exception("Stack is empty")

push("test")

print(pop())

print(stack_list)


