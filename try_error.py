#try: here is a code that can yield errors
#except: here is what to do if the error occurs:

# def main():
#     check()
#
# def check():
#     try:
#         num= int(input("Enter to check if number: "))
#         print("It is a number")
#
#     except ValueError:
#         print("Not a number.")
#
# main()

#why try-except needed: to handle unexpected inputs, to run program even when error occurs

# common types of exception: ValueError, IndexError, TypeError, KeyError, ZeroDivisionError, FileNotFoundError
# x=int(input("num"))
# print(x)

# lists= ["a","b"]
# print(lists[2])

# print("hello"+5)

# dictionary= {"apple":"fruit", "banana":"berry"}
# print(dictionary["cranberry"])

# num=2/0

# with open("education.txt") as file:
#     print("opened file")

#else finally:
# def main():
#     check()
#
# def check():
#     try:
#         num= int(input("Enter to check if number: "))
#         print("It is a number")
#
#     except ValueError:
#         print("Error occured.")
#
#     else: #runs if error didn't occur
#         print("Error didn't occur")
#
#     finally:#runs anyway at last
#         print("program complete")
#
# main()

#handling multiple exceptions:

#multiple except blocks:
try:
    num = int(input("Enter to check if number: "))
    print(10/num)

# except ValueError:
#     print("Enter a valid number")
#
# except ZeroDivisionError:
#     print("Can't divide by zero")

# multiple errors in one except:
except (ValueError, ZeroDivisionError):
    print("Either not number or zero")


