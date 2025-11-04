from modules.expense import Expense
from modules.file_operation import save_expense, read_expenses
from modules.category_summarizer import summarize_by_category

def main_menu():
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Summarize by Category")
    print("4. Exit")

def add_expense():
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ").capitalize()
        date = input("Enter date (YYYY-MM-DD): ")
        exp = Expense(amount, category, date)
        save_expense(exp)
        print("Expense added successfully!")
    except ValueError:
        print("Invalid input. Please enter a number for amount.")

def view_all_expenses():
    expenses = read_expenses()
    if not expenses:
        print("\nNo expenses found.\n")
        return

    print("\n--- All Expenses ---")
    print(f"{'Amount':<10}{'Category':<15}{'Date'}")
    print("-" * 40)
    for amount, category, date in expenses:
        print(f"{amount:<10.2f}{category:<15}{date}")
    print("-" * 40)

def run_app():
    while True:
        main_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            expenses = read_expenses()
            summarize_by_category(expenses)
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1–4.")

if __name__ == "__main__":
    run_app()