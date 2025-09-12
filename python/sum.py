def main():
    
    n = int(input("Enter a positive integer: "))
    your_function(n)

def your_function(n):
    sum_even = 0 

    for i in range(1, n + 1):
        if i % 2 == 0:  
            sum_even += i

    print(f"The sum of even numbers from 1 to {n} is: {sum_even}")

main()
