stack_list = []


def push(elem):
    stack_list.append(elem)
    


def pop(): 
    if len(stack_list) >0:
     val = stack_list[-1]
     del stack_list[-1]
     return val
    
    raise Exception ("Stack is Empty")


push ("test")

print(pop())