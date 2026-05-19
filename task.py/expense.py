import csv
def view_expense():
    try:
        with open('expense.csv',"r")as file:
            reader = csv.reader(file)
            for i,rows in enumerate(reader):
                #print(rows)
                print(f"{i+1} | {' | '.join(rows)}")

    except FileNotFoundError:
        print("NO EXPENSE FOUND.")


def add_expense():
    with open('expense.csv',"a", newline= "")as file:
        writer = csv.writer(file)
        
        date = input("Enter date DD/MM/YYYY :").strip()
        category = input("Enter category :").strip()
        amount = int(input("Enter the amount :").strip())
        writer.writerow([date,category,amount])
        print("Expense added succesfully")
        

def remove_expense():
    try:
        with open('expense.csv',"r")as file:
            reader = list(csv.reader(file))
            for i,rows in enumerate(reader):
                print(f"{i+1} | {' | '.join(rows)}")
            index = int(input("Enter the index you want to remove: "))
            if index < 1 or index > len(reader):
                print ("Invalid index number")
            reader.pop(index-1)
            with open('expense.csv', "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(reader)

                print("Expense removed successfully!")
    except FileNotFoundError:
        print("Nothing to remove.")

while True:
    print("-----Track your expense------ \n1.View Expenses \n2.Add Expenses \n3.Remove Expenses \n4.Exit")
    try:
        selection = int(input("Enter your selection: "))

  
        if selection == 1:
            view_expense()
            
            
        elif selection == 2:
            add_expense()
        

        elif selection == 3:
            remove_expense()
            
        elif selection == 4:
            print("Exiting menu")
            break
        else:
            print("Invalid Selection!!!")
    except ValueError:
        print("Enter the value between 1-4")   
        
