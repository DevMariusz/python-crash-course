person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(person.get("age", "Age not found")) #looks for age key, returns value if found, otherwise returns default message

ages = {
    "John": 30,
    "Alice": 25,
    "Bob": 40
}

for name, age in ages.items():
    print(f"{name} is {age} years old")

for age in ages.values():
    print(f"Age: {age}")


for name in ages.keys():
    print(f"Name: {name}")

for key in ages:
    print(f"Key: {key}")

    