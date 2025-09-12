def main():
    secret_number = 9 

    while True:
        guess = int(input("Enter your guess (-1 to quit): "))

        if guess == -1:
            print("Game exited.")
            break

        if guess < 0:
            print("Negative numbers are not allowed (except -1 to quit). Try again.")
            continue

        if guess == secret_number:
            print("🎉 Correct!")
            break
        else:
            print("Wrong guess, try again.")

main()
