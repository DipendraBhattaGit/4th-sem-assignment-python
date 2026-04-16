# read, write, append,
# DictReader, DictWriter

# Creating and importing own module
#importing specific parts
#importing by renaming
#location

import csv
import sys
sys.path.append("..")

import our_module

print(our_module.sum(2,6))

# with open("student.csv", "r") as file:
#     reader= csv.reader(file)
#     for row in reader:
#         print(row)

#write mode:
# with open ("student.csv", "w", newline="") as file:
#     writer= csv.writer(file)
#     writer.writerow(["name","age"])
#     writer.writerow(["Simran", "32"])

#append mode:
# with open("student.csv", "a", newline="") as file:
#     writer=csv.writer(file)
#     writer.writerow(["Aadikshar", "20"])

# with open("student.csv","r") as file:
#     reader= csv.DictReader(file)
#     for row in file:
#         print(row, end="")

with open("student.csv", "w", newline="") as file:
    writer= csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerow({"name":"Simarn", "age":"66"})
    writer.writerow({"name": "Shyam", "age": "86"})



