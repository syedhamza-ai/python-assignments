from calculationfunction import *

x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
operator = input("Enter your operator: ")

if __name__ =="__main__" :
    if operator == '+':
        print(add(x,y))

    elif operator == '-':
        print(sub(x,y))

    elif operator == '*':
        print(multi(x,y))

    elif operator == '/':
        if y != 0:
            print(divide(x,y))
        else:
          print("Invalid selection!!!")

    else:
        print("Invalid selection!!!")
            
