#  # import sys
# # # # # print("File name:",sys.argv[0], "\nString:", sys.argv[1:])
# # # #
# # # # def main():
# # # #     condition()
# # # #
# # # # def condition():
# # # #     while True:
# # # #         name = input("What's my name: ")
# # # #         if name.lower()=="simran":
# # # #             sys.exit("Correct answer")
# # # #
# # # # if __name__ == '__main__':
# # # #     main()
# # # #
# # #
# # # import random
# # # my_num= round(random.random(),2)
# # # print(my_num)
# # #
# # # my_num1= round(random.uniform(2,3),1)
# # # print(my_num1)
# # #
# # # my_list=["apple", "banana", "cranberry"]
# # # my_choice= random.choice(my_list)
# # # print(my_choice)
# #
# import csv
# #
# # # with open ("student.csv", "r") as file:
# # #     reader= csv.reader(file)
# # #     for row in reader:
# # #         print(row)
# # #
# # # with open ("student.csv", "w") as file:
# # #     writer= csv.writer(file)
# # #     writer.writerow(["Bimi", "2", 3])
# #
# # # with open ("student.csv", "a") as file:
# # #     writer= csv.writer(file)
# # #     writer.writerow(["Bob", 3, 6])
# #
# # with open("student.csv") as file:
# #     reader=csv.DictReader(file)
# #     for row in reader:
# #         print(row["name"], row["class"], row["roll"])
#
# with open("students.csv", "w", newline="") as file:
#     writer=csv.DictWriter(file, fieldnames=["Name","Age"])
#     writer.writeheader()
#     writer.writerow({"Name":"A", "Age":"23"})
#

import my_module
sum1=my_module.sum(2,3)
print("sum of 2 and 3 is:",sum1)
print("radius of a circle:",my_module.radius)