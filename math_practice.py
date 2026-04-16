from our_module import sum as s

def main():
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    addition=s(num1,num2)
    print("Sum of your numbers is:",addition)

main()