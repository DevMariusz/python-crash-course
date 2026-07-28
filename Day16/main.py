class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def have_birthday(self):
        self.age += 1
        print(f"{self.name} is now {self.age}!")
    def bark(self):
        print(f"{self.name} says woof!")
    def fetch(self,item):
        print(f"{self.name} fetches the {item}.")

fido = Dog("Fido", 4)
luna = Dog("Luna", 7)

print(fido.name)
fido.bark()
print(luna.age)
luna.bark()

fido.fetch("ball")
fido.fetch("newspaper")
fido.have_birthday()