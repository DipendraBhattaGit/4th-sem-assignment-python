# def main():
#     name=input("Enter your name: ")
#     print(name_capitalize(name))
#
# def name_capitalize(name):
#     name = input("Enter your name: ")
#     return name.capitalize()
#
# main()

def main():
    number=input("Enter the no. of day: ")
    print(days(number))

def days(number):
    match number:
        case "1":
            return "Sunday"
        case "2":
            return "Monday"
        case "3":
            return "Tuesday"
        case "4":
            return "Wednesday"
        case "5":
            return "Thursday"
        case "6":
            return "Friday"
        case "7":
            return "Saturday"

main()