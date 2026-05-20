expenses= {}
def add_items():
    
    try:
        item= input("Enter item name: ")
        price= float(input("Enter item price: "))
        expenses[item]= price
        print(f"{item} added with price {price}.")
    except ValueError:
        print("Invalid input. Please enter a valid price.")
        
    

def total_expenses():
    total= sum(expenses.values())
    print(f"Total expenses: {total}")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
    else:
        for item, price in expenses.items():
            print(f"{item}: {price}")

def erase():
    if not expenses:
        print("No expenses to clear.")
    else:
        expenses.clear()
        print("All expenses cleared.")

while True:
    print("1.Add item")
    print("2.Show total")
    print("3.Show details")
    print("4.Clear all")
    print("5.Exit")

    choice=int(input("Choose: "))

    if choice== 1:
        print("\n==== ADD ITEM ====")
        add_items()
    elif choice== 2:
        print("\n==== TOTAL EXPENSES ====")
        total_expenses()
    elif choice== 3:
        print("\n==== EXPENSES ====")
        view_expenses()
    elif choice== 4:
        erase()
    elif choice== 5:
        break
    else:
        print("Invalid choice. Please try again.")


