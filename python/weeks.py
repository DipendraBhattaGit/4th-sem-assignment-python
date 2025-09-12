def main():
    num =int(input("enter a number from 1 to 7: "))
    your_function(num)

def your_function(num):
    match num :
        case 1:
            print ("monday")
        
        case 2:
            print ("Tuesday")
        
        case 3:
            print ("Wednesday")
        
        case 4:
            print ("Thursday")
 
        case 5:
            print ("Friday")

        case 6:
            print ("Saturday")
    
        case 7:
            print ("Sunday")
    
        case _:
            print("invalid input")
    
main()