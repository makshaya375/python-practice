#inheritance-Allow class to inherit attribute and functions from another cls
class Animal():
    def __init__(self,name):
        self.name=name
        self.is_alive=True
    def eat(self):
        print(f"{self.name} is eating")
class Dog(Animal):
    def speak(self):
        print("woof")
class Cat(Animal):
    def speak(self):
        print("meow")
dog=Dog("rosie")
cat=Cat("sweety")
print(cat.name)