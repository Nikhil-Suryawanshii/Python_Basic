# 1. Definition (English)
# Method overriding is an OOP concept in which a child class provides its own implementation of a method that is already defined in its parent class.
# परिभाषा (Hindi)
# Method Overriding OOP का एक Concept है, जिसमें Child Class अपने Parent Class में पहले से मौजूद Method को दोबारा Define करती है और उसका अपना Implementation देती है।

class Animal:
    def sound(self):
        print("This is dog sound")

class Cat(Animal):
    def sound(self):
        print("This is cat sound")

obj = Cat()

obj.sound()