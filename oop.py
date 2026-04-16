#what is oop = way of writing programs by craeting objects.

#in python everything is an object.

#object?

#example of car:
#blueprint : properties(color, size), actions(start, stop, fly)
#car

#class=blueprint
#object= actual car you create

# class Car:
#     color= "red"
#     size= 2
#
#     def __init__(self, brand):#special method that runs automatically whenever you make a new car object
#         self.brand = brand
#
#     def start(self):
#         print("vrooommmm")
#
# simran_car= Car("bmw")
# print("size of my car:",Car.size)
# print("color of my car:",Car.color)
# simran_car.start()#Car.start(simran_car)
# print(simran_car.brand)
#
# #self = refers to the current object of the class.
# rajesh_car= Car("toyota")#current object
#
# class Engine(Car):#inheritance
#     pass

# my_engine = Engine("toyota")
# print(my_engine.brand)

class Student:
    def __init__(self, name, grade):
        self.name=name
        self.grade=grade

def main():
    student=get_student()
    print(f"{student.name} is from {student.grade} class")

def get_student():
    name = input("Enter student's name: ")
    grade = input("Enter student's grade: ")
    student= Student(name, grade)
    return student

main()