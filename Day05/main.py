grocery_list = []
item = ""
while item != "done":
    item = input("add item to list or done to exit: ")
    if item != "done":
        grocery_list.append(item)

print("Your grocery list:")
for n, item in enumerate(grocery_list):
    print(f"{n + 1}. {item}")

for n in range(len(grocery_list)):
    print(f"{n + 1}. {grocery_list[n]}")