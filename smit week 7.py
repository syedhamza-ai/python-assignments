'''
list : a collection of hetrogenius data ypes elements
    syntax:
        MyList = [10,30,'t',True,7.8]
'''
'''

mylist = [10,30,'h',True,7.8]
mylist[2] = 't'
print(mylist[2])
'''

#Task: Create a list of user details incde (Name,FName,CNIC,Phone,Add,
#Email and Pass)
#Step 2 :Email Pass match using list
'''
userlist = ['Hamza','Afzal',4130454232033,3322675013,'Hyderabad',
            'syedhamza@gmail.com','abcd']
useremail = input("Enter your email: ")

if useremail == userlist[5]:
    print(userlist[5])
    userpass = input("Enter your password: ")
    if userpass == userlist[6]:
        print(userlist)
    else:
        print("Incorrect password")

else:
    print("error")

'''
userlist = ['Hamza','Afzal',4130454232033,3322675013,'Hyderabad',
            'syedhamza@gmail.com','abcd']
label = ['Name','FName','CNIC','Phone','Add','Email','pass']
useremail = input("Enter your email: ")
userpass = input("Enter your password: ")
if useremail == userlist[5] and userpass == userlist[6]:
    for i in range(0,len(userlist)):
        print(label[i]+":",userlist[i])








