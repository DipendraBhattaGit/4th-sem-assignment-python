import sys
# print("file name: ",sys.argv[0],"\nString:",sys.argv[1:])
# sys.exit()
def main():
    condition()

def condition():
    while True:
        name=(input("What's my name?: ")).lower()
        if name=="shila":
            sys.exit("Correct guess")
main()

