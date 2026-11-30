#Unit 5 Practical Task: Contact Book

contacts = []

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()

    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    print("Contact added successfully.")


def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def delete_contact(name):
    for index, contact in enumerate(contacts):
        if contact["name"].lower() == name.lower():
            del contacts[index]
            print("Contact deleted successfully.")
            return True

    print("Contact not found.")
    return False


def view_all():
    if not contacts:
        print("No contacts available.")
        return

    print("\n--- Contacts ---")
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
    print()


def main():
    while True:
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. View All Contacts")
        print("5. Exit")

        choice = input("Choose an action: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            name = input("Enter the name to search: ").strip()
            result = search_contact(name)
            if result is None:
                print("Contact not found.")
            else:
                print(f"Found: {result['name']} | {result['phone']} | {result['email']}")
        elif choice == "3":
            name = input("Enter the name to delete: ").strip()
            delete_contact(name)
        elif choice == "4":
            view_all()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
