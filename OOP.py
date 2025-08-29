# Object Superhero:
class Superman:
# attributes = name, age
# method = power

    def __init__(self, name, age, power):
        self.name = name
        self.age = age
        self.power = power

# Example usage:
superman = Superman("Clark Kent", 30, "Flight")
print(superman.name, superman.age, superman.power)

#Inheritance
class Batman(Superman):
    def __init__(self, name, age, power, gadget):
        super().__init__(name, age, power)
        self.gadget = gadget
# Example usage:
batman = Batman("Bruce Wayne", 35, "Martial Arts", "Batarang")
print(batman.name, batman.age, batman.power, batman.gadget)

# Polymorphism
class Hero:
    def power(self):
        return "Generic Hero Power"
class Flash(Hero):
    def power(self):
        return "Super Speed"
for hero in (Hero(), Flash()):
    print(hero.power())


