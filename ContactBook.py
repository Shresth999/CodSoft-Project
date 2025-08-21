# Contact Book Application in Python

contacts = {}

def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()
    
    contacts[name] = {"phone": phone, "email": email, "address": address}
    print(f"Contact '{name}' added successfully!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return
    
    print("\n--- Contact List ---")
    for name, details in contacts.items():
        print(f"Name: {name}, Phone: {details['phone']}")
    print()


def search_contact():
    keyword = input("Enter name or phone number to search: ").strip()
    found = False
    
    for name, details in contacts.items():
        if keyword.lower() in name.lower() or keyword == details["phone"]:
            print("\n--- Contact Found ---")
            print(f"Name: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"Address: {details['address']}\n")
            found = True
    
    if not found:
        print("No contact found with that detail.\n")


def update_contact():
    name = input("Enter the name of the contact to update: ").strip()
    if name in contacts:
        print("Leave field blank if you don't want to update it.")
        phone = input(f"New Phone (current: {contacts[name]['phone']}): ").strip()
        email = input(f"New Email (current: {contacts[name]['email']}): ").strip()
        address = input(f"New Address (current: {contacts[name]['address']}): ").strip()

        if phone: contacts[name]["phone"] = phone
        if email: contacts[name]["email"] = email
        if address: contacts[name]["address"] = address

        print(f"Contact '{name}' updated successfully!\n")
    else:
        print("Contact not found.\n")


def delete_contact():
    name = input("Enter the name of the contact to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted successfully!\n")
    else:
        print("Contact not found.\n")


def menu():
    while True:
        print("==== Contact Book ====")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ").strip()
        
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")


# Run the program
menu()
