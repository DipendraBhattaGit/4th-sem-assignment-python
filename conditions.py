# # # #conditions: if elif else
# # # if (5>3):
# # #     print("5 is greater than 3")
# # # if (3>2):
# # #     ...
# # # # elif (2>3):
# # # #     ...
# # # elif (3>5):
# # #     print("3 is greater than 5")
# # #
# # # else:
# # #     print("Both are equal")
# #
# # #write a program to print the grade of students.
# # # A= 90-100
# # # B=80-90
# # # C=70-80
# # # D=60-70
# # # E= below 60
# #
# #
# # # logical operators: and, or, not
# # # if 3>2 and 3<1:
# #     print("3 is largest")
#
#
# marks= int(input("Enter your marks:"))
# if (marks <= 100 and marks >= 90):
#     print("A")
# elif (marks <= 89 and marks >= 80):
#     print("B")
# elif (marks <= 79 and marks >= 70):
#     print("C")
# elif (marks <= 69 and marks >= 60):
#     print("D")
# elif (marks <= 59):
#     print("E")
# # else:
#     print("Your grade is invalid.")


#or
age=int(input("Enter your age:"))
if age<=20 or age>13:
    print("You are a teenager.")
else:
    print("You are not a teenager.")
