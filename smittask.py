#user login task
while True:
    selection = int(input("1.Login\n2.Check user\n0.Exitn\
                        \Please enter your selection: "))
    name = 'Hamza'
    fname = 'Afzal'
    email = 'hamza12@gmail.com'
    cnic = '123456789'
    password = 'abcd'
    status = 'unblocked'
    
    if selection == 1:
        useremail = input("Enter your email:" )
        if useremail == email:
            for i in range(1,4):
                userpass = input("Enter your password: ")
                if userpass == password:
                    print(f"Name: {name}\nFatherName: {fname}\nEmail: {email}\nCnic: {cnic}")
                    
                else:
                    print("Incorrect Password")
            else:
                print("You had entered wrong password for 3 times and you are blocked please call the helplie")
    elif selection == 2:
        pass
    elif selection == 3:
        exit()
    else:
        print("Incorrect selection")
        
        
