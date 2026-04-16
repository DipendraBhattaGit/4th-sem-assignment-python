# # what is oop?
# # what is object?
# # real life example of blueprint and object
# # class eg
# # object eg
# # class (): not a func, constructor call
# # self,why
# # __init__
# #attributes: instance and class
# #inheritance
# #program structure
#
# #Class: blueprint of an object
# class Car:
#     length= 2 # class attributes
#     horsepower= 200
#
#     def start(self): #methods
#         print("vroom")
#
#     def __init__(self, color):#special func that runs auto when an object is created
#         self.color = color #instance attribute
#
# #self: current object
# my_car= Car("Red")#constructor call
# print(my_car.length, my_car.horsepower, my_car.color)
# my_car.start()
#
# your_car= Car("Black")
#
# class Engine(Car): #Ingeritance, Parent= Car, Child= Engine
#     pass
#
# my_engine= Engine("Yellow")
# print(my_engine.horsepower)
#
#


class Student:
    def __init__(self, name, grade):
        self.name=name
        self.grade=grade

def main():
    student= get_student()
    print(f"{student.name} is from {student.grade} class.")

def get_student():
    name= input("Enter student's name: ")
    grade = input("Enter student's grade: ")
    student= Student(name, grade)
    return student

main()