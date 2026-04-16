choice = input("""1
2
3
4
5
Enter your choice""")

match choice:
    case "1":
        print("Your choice is 1")

    case "2":
        print("Your choice is 2")

    case "3":
        print("Your choice is 3")

    case "4":
        print("Your choice is 4")

    case "5":
        print("Your choice is 5")

    case _:
        print("Your choice is",choice)
