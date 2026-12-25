#Inheristance

class Parent:
   def Home(self):
      print("this is my parent class")
class Child(Parent):
    def Car(self):
       print("This is my child inside parent class properties used")

obj = Child()

obj.Home()
obj.Car()



# Multiple Inheristance


class Father:
   
    def Papa(self):
       print("Father has house")

class Mother:
   
    def Mom(self):
       print("Mother has Gold")

class Child(Father,Mother):
   
    def mobile(self):
       print("Child has mobile")

obj = Child()

obj.Papa()
obj.Mom()
obj.mobile()



#Multilevel Inheritance

class Grandfather:

    def land(self):
        print("Grandfather has land")


class Father(Grandfather):

    def house(self):
        print("Father has a house")


class Son(Father):

    def car(self):
        print("Son has a car")


obj = Son()

obj.land()
obj.house()
obj.car()


#  Hierarchical Inheritance

class Father:

    def house(self):
        print("Father has a house")


class Son(Father):

    def car(self):
        print("Son has a car")


class Daughter(Father):

    def bike(self):
        print("Daughter has a bike")


obj1 = Son()
obj2 = Daughter()

obj1.house()
obj1.car()

obj2.house()
obj2.bike()


# Hybrid Inheritance

class A:

    def show(self):
        print("Class A")


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


obj = D()

obj.show()


# Polymorphism

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

obj = Dog()
obj.sound()

obj = Cat()
obj.sound()

obj = Animal()
obj.sound()


# Encapsulation

class Bank:

    def __init__(self):
        self.__balance = 10000

    def get_balance(self):
        return self.__balance


account = Bank()

print(account.get_balance())


# Abstraction

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

obj = Dog()
obj.sound()


