#Polymorphism
class Animal:
    def sound(self):
        return "Some generic animal sound"
class Dog(Animal):
    def sound(self):
        return "Bark"
class Cat(Animal):
    def sound(self):
        return "Meow"
for animal in (Animal(), Dog(), Cat()):
    print(animal.sound())
    print(Dog().sound())
    print(Cat().sound())
    