import csv
def add_expense():
    with open('expense.csv',"a", newline= "")as file:
        writer = csv.writer(file)
        
        date = input("Enter date DD/MM/YYYY :").strip()
        category = input("Enter category :").strip()
        amount = int(input("Enter the amount :").strip())
        writer.writerow([date,category,amount])
        print("Expense added successfully")
def view_expense():
    try:
        with open('expense.csv',"r")as file:
            reader = csv.reader(file)
            for rows in (reader):
                print(' | '.join(rows))

    except FileNotFoundError:
        print("No Expense found.")

def total_expense():
    try:
        with open('expense.csv', "r") as file:
            total = 0

            for line in file:
                parts = line.strip().split(",")

                if len(parts) == 3:
                    total += float(parts[2])

            print("Total Expense:", total)

    except FileNotFoundError:
        print("No Expense!!")
        

def search_by_category():
    try:
        search = input("Search by category: ").strip().lower()

        with open('expense.csv', "r") as file:
            found = False

            for line in file:
                date, category, amount = line.strip().split(",")

                if search == category.strip().lower():
                    print(f"{date} | {category} | {amount}")
                    found = True

            if not found:
                print("Category not found")

    except FileNotFoundError:
        print("No Expense for this category")
    except ValueError:
        print("Corrupted data in file")
                


while True:
    print("----Trak your Expense----\n1.Add Expense\n2.View Expense\n3.Total Expense\n4.Search by category\n5.Exit")
    try:
        choice = int(input(("Enter your choice: ")))
        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expense()
        elif choice == 3:
            total_expense()
        elif choice == 4:
            search_by_category()
        elif choice == 5:
            exit()
        else:
            print("Invalid selection!!!")
    except ValueError:
        print("Enter the value between 1-5")
       
        
