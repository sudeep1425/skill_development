# Python OOP Concepts
# OOP is a way of organizing code that uses objects and classes to represent real-world entities and their behavior.

#components of OOP
# class
# object
# encapsulation
# abstraction
# polymorphism
# inheritance

#1.Class
# A class is a collection of objects. Classes are blueprints for creating objects.
# A class defines a set of attributes and methods that the created objects (instances) can have. 

class Dog:
    species = "Canine"  # Class attribute

    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age  # Instance attribute

# __init__() is a constructor method that runs automatically when a new object is created. It is used to initialize object data.
# self refers to the current object, allowing each object to store and access its own data.


#2.Objects
# An Object is an instance of a Class. It represents a specific implementation of the class and holds its own data.

# class Dog:
#     species = "Canine"  # Class attribute

#     def __init__(self, name, age):
#         self.name = name  # Instance attribute
#         self.age = age  # Instance attribute

# Creating an object of the Dog class
dog1 = Dog("Buddy", 3)
print(dog1.name) 
print(dog1.species)



# the four pillars of OOP are:
# 1. Encapsulation - encapsulation is the bundling of data (attributes) and methods (functions) within a class,
#                    restricting access to some components to control interactions.

# 2. Abstraction -   abstraction hides the internal implementation details while exposing only the necessary functionality.

# 3. Inheritance -   inheritance allows a class (child class) to acquire properties and methods of another class (parent class).

# 4. Polymorphism -  polymorphism means "same operation, different behavior." 
#                    It allows functions or methods with the same name to work differently depending on the type of object they are acting upon.


