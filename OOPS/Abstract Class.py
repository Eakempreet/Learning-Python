# Importing modules for creating abstract classes
from abc import ABC, abstractmethod

# What is abc, ABC, and abstractmethod?
# 1. abc (Abstract Base Classes):
#    - A module in Python that provides the infrastructure for defining abstract base classes.
#    - It is used to enforce that derived classes implement certain methods.
#
# 2. ABC (Abstract Base Class):
#    - A class from the abc module that is used as a base class for creating abstract classes.
#    - Any class that inherits from ABC becomes an abstract class.
#
# 3. abstractmethod:
#    - A decorator provided by the abc module.
#    - It is used to define abstract methods in an abstract class.
#    - Abstract methods must be implemented in any concrete subclass; otherwise, the subclass cannot be instantiated.


# Abstract Class
# An abstract class is a blueprint for other classes. It cannot be instantiated directly.
# It is used to define methods that must be implemented in derived classes.
# Abstract classes are useful when you want to enforce a common interface across multiple subclasses.


class Shape(ABC):  # Abstract class
    @abstractmethod
    def area(self):
        # Abstract method
        # This method must be implemented in any subclass of Shape.
        pass

# Concrete Class: Sqaure
# This class inherits from Shape and provides an implementation for the area method.


class Sqaure(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        # Calculates the area of the square.
        return self.side * self.side

# Concrete Class: Triangle
# This class inherits from Shape and provides an implementation for the area method.


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        # Calculates the area of the triangle.
        return ((1/2) * self.base * self.height)

# Concrete Class: Circle
# This class inherits from Shape and provides an implementation for the area method.


class Circle(Shape):
    PI = 22/7.0  # Constant value for PI

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        # Calculates the area of the circle.
        return self.PI * self.radius * self.radius


# Example Usage
# Creating objects of concrete classes and calculating their areas.
square = Sqaure(4)  # Square with side length 4
circle = Circle(2)  # Circle with radius 2
triangle = Triangle(5, 2)  # Triangle with base 5 and height 2

print(square.area())  # Output: 16
print(circle.area())  # Output: 12.571428571428571
print(triangle.area())  # Output: 5.0


# Abstract Class: Vehicle
# This class serves as a blueprint for all vehicles. It enforces that all subclasses must implement the start_engine method.
class Vehicle(ABC):
    def sound(self):
        # Regular Method
        # This method provides a default implementation for the sound a vehicle makes.
        # Subclasses inherit this method and can override it if needed.
        print("Vrooms")

    @abstractmethod
    def start_engine(self):
        # Abstract Method
        # This method must be implemented in any subclass of Vehicle.
        # It enforces that all concrete subclasses define how the engine starts.
        pass

# Concrete Class: Car
# This class inherits from Vehicle and provides an implementation for the start_engine method.


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

# Concrete Class: Motorcycle
# This class inherits from Vehicle and provides an implementation for the start_engine method.


class Motorcycle(Vehicle):
    def start_engine(self):
        print("Motorcycle engine started.")

# Concrete Class: Cycle
# This class inherits from Vehicle but does not implement the start_engine method.
# Since Cycle does not have an engine, it simply passes, which will cause an error.


class Cycle(Vehicle):
    pass


# Example Usage
car = Car()
motorcycle = Motorcycle()

car.start_engine()  # Output: Car engine started.
motorcycle.start_engine()  # Output: Motorcycle engine started.

# Attempting to instantiate Cycle will throw an error because it does not implement start_engine.
# Uncommenting the following lines will raise a TypeError:
# cycle = Cycle()
# cycle.start_engine()


# Difference Between Abstract Class and Instance Class
# 1. Abstract Class:
#    - An abstract class is a blueprint for other classes.
#    - It cannot be instantiated directly.
#    - It may contain abstract methods (methods without implementation) that must be implemented in derived classes.
#    - Abstract classes are used to enforce a common interface across multiple subclasses.
#    - Example: The "Vehicle" class in this code is an abstract class.
#
# 2. Instance Class:
#    - An instance class is a concrete class that provides full implementations for all its methods.
#    - It can be instantiated directly to create objects.
#    - Instance classes inherit from abstract classes and implement their abstract methods.
#    - Example: The "Car" and "Motorcycle" classes in this code are instance classes because they implement the "start_engine" method from the "Vehicle" abstract class.

# Interface Class
# An interface class is similar to an abstract class but is used to define a contract for subclasses.
# All methods in an interface class are abstract methods, meaning they must be implemented in any subclass.
# Python does not have a built-in "interface" keyword, but we can use abstract classes to create interfaces.

class Animal(ABC):  # Interface class
    @abstractmethod
    def make_sound(self):
        # Abstract method
        # This method must be implemented in any subclass of Animal.
        pass


class Dog(Animal):  # Concrete class implementing the interface
    def make_sound(self):
        return "Woof!"


class Cat(Animal):  # Concrete class implementing the interface
    def make_sound(self):
        return "Meow!"


# Example Usage
dog = Dog()
cat = Cat()

print(dog.make_sound())  # Output: Woof!
print(cat.make_sound())  # Output: Meow!

# Explanation:
# - The "Animal" class acts as an interface, enforcing that all subclasses implement the "make_sound" method.
# - The "Dog" and "Cat" classes provide their own implementations of the "make_sound" method.
