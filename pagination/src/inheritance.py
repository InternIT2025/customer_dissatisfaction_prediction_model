class Animal :
   def __init__(Animal,name):
      Animal.name = name

   def eat(Animal):
      print(f"{Animal.name}is eating")

class Dog(Animal):
   def bark(Animal):
      print(f"{Animal.name} is barking ! Woof Woof!")

dog1 = Dog("Tom")
dog1.eat()
dog1.bark()



class Vehicle :
   def __init__(Vehicle,name):
      Vehicle.name = name

   def drive(Vehicle):
      print(f"{Vehicle.name} is driving")

class Car(Vehicle):
   def run(Vehicle):
      print(f"{Vehicle.name} is running ")

car1 = Car("Toyota")
car2 = Car("Kia")
car1.drive()
car2.run()

