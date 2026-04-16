#yields valueerror:
try:
    num = int(input("enter a number: "))
except ValueError:
    print("error occured")
else:
    print("Error didn't occur")
finally:
    print("Program ended")

# common exceptions: ValueError, TypeError, KeyError, IndexError, FileNotFoundError, ZeroDivisionError

# print("hello"+5)

# fruits={"apple":"red", "banana":"yellow"}
# print(fruits["mango"])

# numbers=[1,2,3,4]
# print(numbers[4])

# print(5/0)

