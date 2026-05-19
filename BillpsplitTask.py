# Bill splitting program

bill = int(input("Enter your bill amount: "))
person = int(input("Enter amount of persons:"))
if person == 0:
    print("The amount of person can't be zero")
elif bill <= 0:
    print("Enter valid amount")
else:
    print("Per head amount is: ",bill//person)

# even odd and multiple of 5
'''
number = int(input("Enter your number: "))
if number % 2 != 0:
    print(f"{number} is an odd number")
    if number % 5 == 0:
        
        print(f"{number} is multiple of 5")
else:
    print(f"{number} is an even number")
    if number % 5 == 0:
        
        print(f"{number} is multiple of 5")
'''
# Star Triangle
'''
stars = int(input("Enter the number of rows: "))
for i in range(0,stars+1):
    print(" "*(stars-i)+"* "*i)
for i in range(stars-1,0,-1):
    print(" "*(stars-i)+"* "*i)
'''
'''
stars=5
for i in range(stars+1):
    print(" "*(stars-i)+"* "*i)
'''