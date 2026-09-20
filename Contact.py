#Contact Book Manager
#features:
#1 Add,view,edit,delete contact
#2 Search contact by name or phone
#3 Save file to (Json/CSV)
#4 Display all contacts in formatted list

def add_contacts(contacts):
        contact = input("Enter 11 numbers(as a single character): ").strip()   
        if not (len(contact) == 11 and contact.isdigit()):                
                print("Invalid entry")
                return
        name = input("Enter a name for the contact: ").strip()
        if not name:
                print("Can't add empty contact")
                return
        contacts[name] = contact
        print(f'Added contact: {name} -> {contact}')
def view_contacts(contacts):
        if not contacts:
                print("No contact to display please add some...")
                return
        print("Your contacts: ")
        for idx, (name, number) in enumerate(contacts.items(), start=1):
                print(f"{idx}. {name} -> {number}")
        print()
def delete_contact(contacts):
        if not contacts:
                print("No contact to delete please add some: ")
                return
        view_contacts(contacts)
        choice = input("Enter contact to remove ").strip()
        if not choice:
                print("No contact entered")
                return
        try:
                num = int(choice)
        except ValueError:
                print("This is not a contact")
                return
        if 1 <= num <= len(contacts):
                removed = contacts.pop(num - 1)
                print(f"Removed contact: "'{removed}')
        else:
                print(f"Please select a number from the menu")
def main():
        contacts = {}
        menu = ("\n ---Contact Book---\n"
                "1. Add contact\n"
                "2. View contact\n"
                "3. Delete contact\n"
                "4. Exit"
                )
        while True:
                print(menu)
                choice = input("Choose (1-4): ").strip()
                if choice == "1":
                        add_contacts(contacts)
                elif choice == "2":
                        view_contacts(contacts)
                elif choice == "3":
                        delete_contact(contacts)
                elif choice == "4" or choice.lower() in ("q", "quit", "exit"):
                        print("Goodbye!")
                        break
                else:
                        print("Invalid choice.")
if __name__ == "__main__":
    main()

