
# try:
#     
#     division = 18 / 0
#     
# except Exception as  e:
#     print(e)
#     

text = 'x'

try:
    while True:
        text += text
        print(len(text))
        
except MemoryError as e:
    print(e)
    


