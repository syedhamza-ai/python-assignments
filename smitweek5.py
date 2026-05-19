'''
for i in range(1,11):
    print(i*9)
'''
'''
for i in 'abcdefgh':
    print(i,end=",")
'''
'''
table=int(input("Enter your number:"))
while table <11:
    print(table)
    table = table * 1
'''
'''
stars = int(input("Enter the no for stars in one line: "))
for i in range(0,4):
    print("*"*stars)
    
'''
'''
stars = int(input("Enter the no for stars in one line: "))
for i in range(0,stars+1):
    print("*"*i)
'''
'''
stars = 5
for i in range(1,stars):
    print(" "*(stars - i),end= '')
    print("* "*i)
for i in range(stars,0,-1):
    print(' '*(stars-i)+'* '*i)
'''
stars = 5
i = 1
while i< stars:
    print(' '*(stars-1)+'* '*i)
    i += 1
i = stars
while i > 0:
    print(' '*(stars-1)+'* '*i)
    i -= 1      
    
