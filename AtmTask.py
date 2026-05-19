# Create an atm machine to count notes

number = int(input("Enter your number: "))
if number % 500 != 0:
    print ("The number shoukd be multiple of 500")
else:
    _5000 = number // 5000
    number = number % 5000
    _1000 = number // 1000
    number =  number % 1000
    _500 =  number // 500
    number = number % 500
    print("5000 notes:",_5000)
    print("1000 notes:",_1000)
    print("500 notes:",_500)


    
    
