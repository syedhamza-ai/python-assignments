
'''
x = "a2"
print(type(x))
#Notebooklm
#resource.ai
'''
'''
data = [['Hamza','Afzal','3322675013','hamza@gmail.com','hamza123'],
        ['Ali','Mehmood','3343255232','ali@gmail.coom','ali123'],
        ['Abdullah','Affan','3347239253','abdullah@gmail.coom','abd123'],
        ['Saad','Salman','3352357845','saad@gmail.coom','saad123'],
        ['Abbas','Hammad','3332559953','abbas@gmail.coom','abbas123']]

user_name=input("Enter your name: ")
user_pass = input("Enter your pass: ")

for i in range(len(data)): 
    if user_name == data[i][0] and user_pass == data[i][4]:
        print("User matched")
        print("Name:" ,user[0])
        print("FName:" ,user[1])
        print("Number:" ,user[2])
        print("Email:",user[3])
        print("pass:",user[4])
        break
else:
    print("User not found!!")
'''

a = [[[11,12,13],['a1','a2','a3'],['b1','b2','b3']],
     [[21,22,23],['c1','c2','c3'],['d1','d2','d3']],
      [[31,32,33],['e1','e2','e3'],['f1','f2','f3']]]

print(a[1][1][1])
# 5 cars 3 company

'''
['Company','Car Name','Model','Year','Price']
Task for week 8: Showroom management system.
 step 1: Store details of atleast for atleast 3 companies in a
        miltidimentional list
 step 2: Create a nemu for the user and ask for sell or buy the car.
     menu:
         1.Buy
         2.Sell
         3.Exit
         Enter your selection:
 step 3: For buy option show user another menu for the car companies.
      menu:
          1.Toyota
          2.Suzuki
          3.Kia
          Enter your selection:
 step 4: If the user select the company then show them all cars that are
       available for sell on your showroom.
     menu:
         1.Corolla
         2.Yaris
         3.Grande
         Enter your selection: 
 step 5: If the user selects any car show them all the details about that car
       and 

         


          
         










