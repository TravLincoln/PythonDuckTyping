# "Duck Typing" = Another way to achieve polymorphism besides Inheritance
#                 Object must have minimum necessary attributes / methods
#                 "If it looks like a duck and quacks like a duck, it must be a duck"
#                  As long as an object resembles another, it could also be treated of that type

class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WOOF")

class Cat(Animal):
    def speak(self):
        print("MEOW")

# Car object must have the minimum necessary attributes and methods
class Car:
    alive = False

    def speak(self):
        print("HONK")


animals = [Dog(), Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive)
    print()