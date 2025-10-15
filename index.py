# class  Person:
#     def __init__(self, name, age):
#         self.__age = age
#         self.__name = name
    
#     def set_name(self, newname):
#         self.__name = newname

#     def get_name(self):
#         return self.__name
    
#     def set_age(self, newage):
#         if newage > 0:
#             self.__age = newage
    
#     def get_age(self):
#         if self.__age > 0:
#             return self.__age
        


# class Car:
#     def __init__(self, brand, speed):
#         self.__brand = brand
#         self.__speed = speed
    
#     def accelerate(self, add):
#         if self.__speed + add > 0:
#             self.__speed+=add

#     def brake(self, reduce):
#         if self.__speed - reduce > 0:
#             self.__speed -= reduce

#     def info(self):
#         return f"brand: {self.__brand}, currence speed: {self.__speed}"



# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.__grade = grade
#     def introduce(self):
#         print(f"My name is {self.name}, my age is {self.age}, my grade is {self.__grade}")
#     def set_grade(self, newgrade):
#         self.__grade = newgrade
#         self.age += 1


# class Animal:
#     def ___init__(self, name, sound):
#         self.__name = name
#         self.__sound = sound
    
#     def make_sound(self):
#         return 0

# class Dog(Animal):
#     def __init__(self, name, sound):
#         super().__init__(name, sound)
    
#     def make_sound(self):
#         print("Гав!")

# class Cat(Animal):
#     def __init__(self, name, sound):
#         super().__init__(name, sound)
    
#     def make_sound(self):
#         print("Мяу!")


# class Account:
#     def __init__(self, owner, balance):
#         self.__owner = owner
#         self.__balance = balance
    
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def with_draw(self, amount):
#         if self.__balance >= amount > 0:
#             self.__balance -= amount

#     def get_balance(self):
#         return self.__balance
    
# class SavingAccount(Account):
#     def __init__(self, owner, balance, interest_rate):
#         super().__init__(owner, balance)
#         self.__interest_rate = interest_rate
    
#     def add_interest(self):
#         interest = self.__balance * self.__interest_rate
#         self.deposit(interest)



# class Vehicle:
#     def __init__(self, max_speed):
#         self.__max_speed = max_speed

#     def get_max_speed(self):
#         return self.__max_speed


# class Car(Vehicle):
#     def info(self):
#         print(f"Тип: Машина. Максимальная скорость: {self.get_max_speed()} км")


# class Bike(Vehicle):
#     def info(self):
#         print(f"Тип: Велосипед. Максимальная скорость: {self.get_max_speed()} км")


# class Bus(Vehicle):
#     def info(self):
#         print(f"Тип: Автобус. Максимальная скорость: {self.get_max_speed()} км")


# class Employee:
#     def __init__(self, name, salary):
#         self.__name = name
#         self.__salary = salary

# class Manager(Employee):
#     def _init_(self, name, salary, department):
#         super().__init__(name, salary)
#         self.__department = department

#     def display_info(self):
#         print(f"Имя: {self.__name}, Зарплата: {self.__salary}, Отдел: {self.__department}")


# import math

# class Shape:
#     def area(self):
#         return 0


# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         print(f"piR^2 = {math.pi * (self.radius ** 2)}")


# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         print(f"width * height =  {self.width * self.height}")