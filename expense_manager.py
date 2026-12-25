from storage import load_expenses,save_expenses
from datetime import date
def add_expense(): 
    expenses = load_expenses() 
    expense_id = max( 
        [expense["id"] for expense in expenses], 
        default=0 )+ 1 
    category = input("Enter category: ").strip().title()
    if not category:
        print("Category cannot be empty!")
        return
    description = input("Enter description: ").strip() 
    if not description:
        print("Description cannot be empty!")
        return
    try: 
        amount = float(input("Enter amount: ")) 
        if amount <= 0: 
            print("Amount must be greater than zero.") 
            return 
    except ValueError: 
        print("Please enter a valid amount.") 
        return 
    expense = { 
        "id": expense_id, 
        "date": str(date.today()), 
        "category": category, 
        "description": description, 
        "amount": amount 
    } 
    expenses.append(expense) 
    save_expenses(expenses) 
    print("Expense added successfully!")
def view_expenses():
    expenses=load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    print("\n===========EXPENSES HISTORY============")
    for expense in expenses:
        print("---------------------------")
        print("ID          :",expense["id"])
        print("Date        :",expense["date"])
        print("Category    :",expense["category"])
        print("Description :",expense["description"])
        print("Amount      :Rs.",expense["amount"])
    print("---------------------------")
def search_expenses():
    expenses=load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    search_text=input("Enter category to search: ").strip().lower()
    if not search_text:
        print("Search cannot be empty!")
        return
    found=False     
    for expense in expenses:
        if(search_text in expense["category"].lower() or
           search_text in expense["description"].lower()):
            print("\nExpenses found!") 
            print("---------------------------")
            print("ID          :",expense["id"])
            print("Date        :",expense["date"])
            print("Category    :",expense["category"])
            print("Description :",expense["description"])
            print("Amount      :Rs.",expense["amount"])  
            found=True
    if not found:
        print("no expenses found in this category.")
def delete_expenses():
    expenses=load_expenses()
    if not expenses:
        print("No expenses found ")
        return
    expenses_id=input("enter expenses ID to delete: ")
    found=False
    for expense in expenses:
        if str(expense["id"])==expenses_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expenses delete successfully!")
            found=True 
            break
    if not found:
        print("Expenses ID not found!")                    
