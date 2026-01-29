class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"My name is {self.name} with age {self.age}")

faang = Person("Faang", 34)
faang.show()
Person.show(faang)
