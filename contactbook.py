import json

file_name = "contacts.json"

# Load contacts from file (NO exception handling)
with open(file_name, "r") as file:
    contacts = json.load(file)

def save_contacts():
    with open(file_name, "w") as file:
        json.dump(contacts, file, indent=4)

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")

        contacts[name] = {"phone": phone, "email": email}
        save_contacts()
        print("Contact added!")

    elif choice == "2":
        name = input("Enter name to update: ")

        if name in contacts:
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            contacts[name] = {"phone": phone, "email": email}
            save_contacts()
            print(" Contact updated!")
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            save_contacts()
            print("Contact deleted!")
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to search: ")

        if name in contacts:
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])
        else:
            print("Contact not found!")

    elif choice == "5":
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
import json

file_name = "contacts.json"

# Load contacts from file (NO exception handling)
with open(file_name, "r") as file:
    contacts = json.load(file)

def save_contacts():
    with open(file_name, "w") as file:
        json.dump(contacts, file, indent=4)

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")

        contacts[name] = {"phone": phone, "email": email}
        save_contacts()
        print("Contact added!")

    elif choice == "2":
        name = input("Enter name to update: ")

        if name in contacts:
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            contacts[name] = {"phone": phone, "email": email}
            save_contacts()
            print("Contact updated!")
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            save_contacts()
            print("Contact deleted!")
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to search: ")

        if name in contacts:
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])
        else:
            print("Contact not found!")

    elif choice == "5":
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
import json

file_name = "contacts.json"

# Load contacts from file (NO exception handling)
with open(file_name, "r") as file:
    contacts = json.load(file)

def save_contacts():
    with open(file_name, "w") as file:
        json.dump(contacts, file, indent=4)

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")

        contacts[name] = {"phone": phone, "email": email}
        save_contacts()
        print("Contact added!")

    elif choice == "2":
        name = input("Enter name to update: ")

        if name in contacts:
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            contacts[name] = {"phone": phone, "email": email}
            save_contacts()
            print("Contact updated!")
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            save_contacts()
            print("Contact deleted!")
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to search: ")

        if name in contacts:
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])
        else:
            print("Contact not found!")

    elif choice == "5":
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
