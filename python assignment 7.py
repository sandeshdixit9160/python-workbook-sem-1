# ======================================================
# ASSIGNMENT 7 : OBJECT ORIENTED PROGRAMMING IN PYTHON
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Create a simple Student class
class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)

s1 = Student("Rahul", 101)
s1.display()


# Q2. Class with attributes and methods
class Marks:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        else:
            return "D"

m1 = Marks("Anita", 85)
print("Grade:", m1.grade())


# -------------------------------
# SET B
# -------------------------------

# Q1. Demonstrate Inheritance
class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Name:", self.name)

class Employee(Person):
    def __init__(self, name, emp_id):
        super().__init__(name)
        self.emp_id = emp_id

    def show_details(self):
        print("Employee ID:", self.emp_id)

e1 = Employee("Amit", 501)
e1.show()
e1.show_details()


# Q2. Method Overriding (Polymorphism)
class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

a = Animal()
d = Dog()

a.sound()
d.sound()


# -------------------------------
# SET C
# -------------------------------

# Q1. Encapsulation using private variable
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Balance:", self.__balance)

acc = BankAccount(5000)
acc.deposit(2000)
acc.withdraw(1000)
acc.show_balance()


# Q2. Class method and Static method
class College:
    college_name = "MES Abasaheb Garware College"

    def __init__(self, student):
        self.student = student

    @classmethod
    def show_college(cls):
        print("College Name:", cls.college_name)

    @staticmethod
    def info():
        print("This is B.Sc Data Science Program")

c1 = College("Shree")
College.show_college()
College.info()
