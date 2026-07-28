

#list of dictionaries containing contact information
contacts = [
    {"name": "John", "phone": "123-456-7890"},
    {"name": "Alice", "phone": "987-654-3210"},
    {"name": "Bob", "phone": "555-555-5555"}
]

search_name = input("Enter the name to search for: ")

#loop through the list of contacts to find the one matching the search name
for contact in contacts:
    if contact["name"] == search_name:
        print(f"Found contact: {contact['name']} - {contact['phone']}")
        break
else:
    print("Contact not found.")

# or check if the contact exists using a list comprehension
if search_name in [contact["name"] for contact in contacts]:
    print("Contact exists.")
else:
    print("Contact does not exist.")




#dictionary of dictionaries containing contact information
contacts2 = {
    "maya":{"phone": "111-222-3333", "email": "maya@example.com"},
    "john":{"phone": "123-456-7890", "email": "john@example.com"},
    "alice":{"phone": "987-654-3210", "email": "alice@example.com"}
}

search_name2 = input("Enter the name to search for in contacts2: ")

#check if the contact exists in the dictionary of dictionaries
if search_name2.lower() in contacts2:
    contact = contacts2[search_name2.lower()]
    print(f"Found contact: {search_name2} - Phone: {contact['phone']}, Email: {contact['email']}")
else:
    print("Contact not found in contacts2.")

#or use get to retrieve contact information safely
info = contacts2.get(search_name2.lower())
if info:
    print(f"Contact info: Phone: {info['phone']}, Email: {info['email']}")
else:
    print("Contact info not found.")

add_person = input("would you like to add a person to contacts2? (yes/no): ")
if add_person.lower() == "yes":
    name = input("Enter the name: ").capitalize()
    phone = input("Enter the phone number: ")
    email = input("Enter the email address: ")
    contacts2[name] = {"phone": phone, "email": email}
    print(f"Added contact: {name} - Phone: {phone}, Email: {email}")

print(contacts2)