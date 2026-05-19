# practice task


#Task 1:Take input from user if age is greater then 18 ptint you are eligble else not
'''
age =  int(input("Enter you age:"))
if age>=18:
    print("You are Eligible")
else:
    print("You are not Eligible")
'''


#Task 2:Simple calculator
'''
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
operator= input("Enter operator +,-,*,/ :")
if operator == "+":
    print(f"{num1}+{num2}=",num1+num2)
elif operator == "-":
    print(f"{num1}-{num2}=",num1-num2)
elif operator == "*":
    print(f"{num1}*{num2}=",num1*num2)
elif operator == "/":
    if num2==0:
        print("Division with 0 is not allowed")
    else:
        print(f"{num1}/{num2}=",num1/num2)
else:
    print("Invalid Operator")

'''

#Task 3:Store email and pass and give only 3 atempts to login
# not done need while loop
'''
email="syedhamza@gmailm.com"
password="smitmemon"
user_email=print("Enter your email:").strip().lower()
user_password=print("Enter your password:").strip()
if email==user_email and password == user_password:
    print("login sucessfull")
elif emailnot==user_email and password==user_password:
    print("2 attempts left")

elif emailnot==user_email and password==user_password:
    print("1 attempts left")
    
else emailnot==user_email and password==user_password:
    print("login failed account is locked for 5 minutes")
    
'''
#Task 4:Take marks fromuser and print grade
'''
marks=int(input("Enter your marks:"))
if marks<=0 or marks>100:
    print("Invalid marks")
else:
    if marks>=90:
        print("A+")
    elif marks>=80:
        print("A")
    elif marks>=70:
        print("B+")
    elif marks>=60:
        print("B")
    else:
        print("Fail")

'''
#Task 5:Ask for password and if password len is less then 8 its weak if more then 8 its strong
'''
password=input("Enter your password:").strip()
if len(password)>=8:
    print("Strong Password")
else:
    print("Weak Password")
'''
#Task 6:Ask for username should be less then equal to 5 must contail a number and should not have space in betweeen
'''
username=input("Enter your username:").strip()
if(
    len(username)>=5
    and " " not in username
    and ("0" in username or "1" in username or "2" in username or "3" in username
     or "4" in username or "5" in username or "6" in username or "7" in
     username or "8" in username or "9" in username)):
    print("name confirmed")
else:
    print("write a longer name")

'''
#Task 7:













    
