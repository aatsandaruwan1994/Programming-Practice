#build a simple phone book app
#we should be able to add contact
#we should be able to search contact
#we should be able to delete a contact
#we should be able to store multiple numbers for a person

contacts = {}
def add_contact(name , phone_no):
    if name in contacts.keys():
        contacts[name].append(phone_no)
        print(f"contact updates successfully for - { name } contacts - {contacts[name]}")
    else:
        contacts[name] = [phone_no]
        print(f"contact added successfully name - {name} phone no - {phone_no}")

def search_contacts(name):
    if name in contacts:
        print(f"contacts no for user - {name} : {contacts[name]}")
    else:
        print("contact not found")
def delte_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"contacts - {name} successfully deleted")

def run_app():

    print(
        '''
        1) Press 1 to add a contact
        2) Press 2 to search
        3) Press 3 to delete 
        '''

    )

    user_choice = int(input("Enter your selection"))

    if user_choice == 1:
        name = input("Enter name")
        phone = input("Enter the number")

        add_contact(name , phone)

