import sys

contacts = {}
def main():
    while True:
        print("\n--- CONTACT BOOK ---")
        print("1. Add    2. View    3. Search")
        print("4. Update 5. Delete  6. Exit")
        choice = input("\nChoose an option (1-6): ").strip()
        if choice == '1':
            name = input("Name: ").strip()
            if name in contacts:
                print("Contact already exists!")
            else:
                phone = input("Phone: ")
                email = input("Email: ")
                address = input("Address: ")
                contacts[name] = {"phone": phone, "email": email, "address": address}
                print("Contact saved!")
        elif choice == '2':
            if not contacts:
                print("List is empty.")
            else:
                print("\n--- ALL CONTACTS ---")
                for name, info in contacts.items():
                    print(f"{name} | {info['phone']}")
        elif choice == '3':
            query = input("Search Name or Phone: ").lower()
            found = False
            for name, info in contacts.items():
                if query in name.lower() or query in info['phone']:
                    print(f"\nFound: {name}\nPhone: {info['phone']}\nEmail: {info['email']}\nAddress: {info['address']}")
                    found = True
            if not found: print("No match found.")
        elif choice == '4':
            name = input("Name to update: ").strip()
            if name in contacts:
                print("Updating (Leave blank to keep current value)")
                contacts[name]['phone'] = input(f"New Phone [{contacts[name]['phone']}]: ") or contacts[name]['phone']
                contacts[name]['email'] = input(f"New Email [{contacts[name]['email']}]: ") or contacts[name]['email']
                contacts[name]['address'] = input(f"New Address [{contacts[name]['address']}]: ") or contacts[name]['address']
                print("Updated!")
            else:
                print("Not found.")
        elif choice == '5':
            name = input("Name to delete: ").strip()
            if name in contacts:
                del contacts[name]
                print(f"Deleted {name}.")
            else:
                print("Not found.")
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()