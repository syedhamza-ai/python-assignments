        #Toyota
data = [[['Toyota','Corolla','Altis X','2024',6500000],
        ['Toyota','Yaris','ATIV X','2024',5000000],
        ['Toyota','Fortuner','Legender','2024',15000000],
        ['Toyota','Hilux','Revo','2024',14000000],
        ['Toyota','Corolla Cross','Hybrid','2024',8000000]],
         #Honda
        [['Honda','Civic','RS','2024',9500000],
        ['Honda','City','Aspire','2024',5500000],
        ['Honda','BR-V','i-VTEC','2024',6500000],
        ['Honda','HR-V','VTi','2024',8000000],
        ['Honda','Accord','Hybrid','2023',22000000]],
         #Suzuki
        [['Suzuki','Alto','VXL AGS','2025',3300000],
        ['Suzuki','Cultus','VXL','2025',4300000],
        ['Suzuki','Swift','GLX CVT','2025',4700000],
        ['Suzuki','Wagon R','VXL','2024',3200000],
        ['Suzuki','Ravi','Pickup','2025',2000000]]]

while True:
    selection = int(input("1.Buy \n2.Sell \n3.Exit \
                     \nPlease enter your seletion: "))
    if selection == 1:
        companies = int(input("1.Toyota \n2.Honda \n3.Suzuki \
                                \nPlease select your company: "))
        if companies == 1:
            cars = int(input("1.Corolla \n2.Yaris \n3.Fortuner \n4.Hilux \n5.Corolla Cross \
                                \nPlease select your car: "))
            
            for i in range(len(data)):
                print(data [companies-1][0][0])
            
        
        elif companies == 2:
            cars = int(input("1.Civic \n2.City \n3.BR-V \n4.HR-V \n5.Accord \
                                \nPlaese enter your car: "))
        elif companies == 3:
            cars = int(input("1.Alto \n2.Cultus \n3.Swift \n4.Wagon R \n5.Ravi \
                                \nPlaese enter your car: "))
        else:
            print("Invalid selection!!")
            break
    elif selection == 2:
        companies = int(input("1.Toyota \n2.Honda \n3.Suzuki \
                                \nPlease select your company: "))
        if companies == 1:
            cars = int(input("1.Corolla \n2.Yaris \n3.Fortuner \n4.Hilux \n5.Corolla Cross \
                                \nPlease select your car: "))
        elif companies == 2:
            cars = int(input("1.Alto \n2.Cultus \n3.Swift \n4.Wagon R \n5.Ravi \
                                \nPlaese enter your car: "))
        elif companies == 3:
            cars = int(input("1.Civic \n2.City \n3.BR-V \n4.HR-V \n5.Accord \
                                \nPlaese enter your car: "))
        else:
            print("Invalid selection!!")
            break
    elif selection == 3:
        exit()

    else:
        print("Invalid selection!!")
        break


'''
Task for week 8: showroom managment system.
    step1: Store details of atleast five cars for atleast 3 companies in a
           multi dimesional list.
    step2: Create a menu for the user and ask for sell or buy the car.
        menu:
            1.Buy
            2.Sell
            0.Exit
            Enter your selection:
    step3: For Buy option show user another menu for the car companies.
        menu:
            1.Toyota
            2.Suzuki
            3.Kia
            Enter your selection:
    step4: if the user selects the company than show them all cars that are
           available for sell on your showroom.
        menu:
            1.Corolla
            2.Yaris
            3.Grande
            Enter your selection:
    step5: if the user selects any car show tham all details about that car and
           thanks for shopping message.
'''

