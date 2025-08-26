class Animal:
    def __init__(self, name):
        self.name = name

class Bird(Animal):
    def move(self):
        return f"{self.name} is Flying!"
    

class Fish(Animal):
    def move(self):
        return f"{self.name} is Swimming!"
    
class Cheetah(Animal):
    def move(self):
        return f"{self.name} is Running!"
    
class Snake(Animal):
    def move(self):
        return f"{self.name} is Slithering!"
    
  #test with animals
print("===testing animals===")
animals = [Bird("Parrot"), Fish("Goldfish"), Cheetah("Cheetah"), Snake("Cobra")]
for animal in animals:
    print(animal.move())

#demonstrating polymorphism
for animal in animals:
    print(f"{animal.name} moves by: {animal.move()}")
  