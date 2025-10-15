from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return "Woof!"
class Cat(Animal):
    def speak(self):
        return "Wow!"
class Frog(Animal):
    def speak(self):
        return "Gua!"
def animal_speak(animal:Animal):
    print(animal.speak())
dog = Dog()
cat = Cat()
frog = Frog()
animal_speak(dog)
animal_speak(cat)