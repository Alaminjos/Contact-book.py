#Contact Book Manager
#features:
#1 Add,view,edit,delete contact
#2 Search contact by name or phone
#3 Save file to (Json/CSV)
#4 Display all contacts in formatted list

contact = input("Enter 11 numbers(as a single character): ").strip()
    
if len(contact) == 11 and contact.isdigit():
        print("You entered: ",contact)
        print()
else:
        print("Invalid entry")
name = input("Enter a name for the contact: ")
storage = {}
storage[name] = contact
print("Do you want to quit?")
print()

