import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = r"C:\Users\prade\OneDrive\Documents\Projects\Expense tracker\expenses.csv"


def load_expenses():
    """Load expenses from CSV file on startup."""
    expenses = []
    if not os.path.exists(FILE_NAME):
        return expenses

    try:
        with open(FILE_NAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(
                    {
                        "date": row["Date"],
                        "category": row["Category"],
                        "amount": float(row["Amount"]),
                    }
                )
    except Exception as e:
        print(f"Error loading file: {e}")

    return expenses

FILE_NAME = r"C:\Users\prade\OneDrive\Documents\Projects\Expense tracker\expenses.csv"

def save_expenses(expenses):
    """Save all expenses to CSV file (creates folder automatically if missing)."""
    try:
        folder_path = os.path.dirname(FILE_NAME)
        if folder_path and not os.path.exists(folder_path):
            os.makedirs(folder_path, exist_ok=True)
        with open(FILE_NAME, mode="w", newline="") as file:
            fieldnames = ["Date", "Category", "Amount"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for exp in expenses:
                writer.writerow({
                    "Date": exp["date"],
                    "Category": exp["category"],
                    "Amount": exp["amount"]
                })
        print(f"\nData saved successfully to: {FILE_NAME}")
    except Exception as e:
        print(f"\nError saving file: {e}")


def add_expense(expenses):
    """Add a new expense with validation."""
    print("\n--- Add Expense ---")

    # Validate Amount
    while True:
        try:
            amount = float(input("Enter amount ($): "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numerical value.")

    # Category Selection
    category = input("Enter category (e.g., Food, Transport, Utilities): ").strip().title()
    if not category:
        category = "Other"

    date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date_str:
        date_str = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Using today's date instead.")
            date_str = datetime.today().strftime("%Y-%m-%d")

    expenses.append({"date": date_str, "category": category, "amount": amount})
    print(f"Successfully added: ${amount:.2f} under '{category}' on {date_str}")


def view_expenses(expenses):
    """Display all recorded expenses."""
    print("\n--- View All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10}")
    print("-" * 42)
    for exp in expenses:
        print(f"{exp['date']:<12} | {exp['category']:<15} | ${exp['amount']:<10.2f}")


def generate_report(expenses):
    """Calculate and display total spending, category totals, and highest expense."""
    print("\n--- Expense Report ---")
    if not expenses:
        print("No data available for reports.")
        return

    total_spent = sum(exp["amount"] for exp in expenses)
    category_totals = {}
    highest_expense = expenses[0]

    for exp in expenses:
        category = exp["category"]
        category_totals[category] = category_totals.get(category, 0) + exp["amount"]

        if exp["amount"] > highest_expense["amount"]:
            highest_expense = exp

    print(f"Total Spent: ${total_spent:.2f}")
    print(f"Highest Single Expense: ${highest_expense['amount']:.2f} ({highest_expense['category']} on {highest_expense['date']})")
    
    print("\nSpending by Category:")
    for cat, amt in category_totals.items():
        percentage = (amt / total_spent) * 100
        print(f" - {cat:<12}: ${amt:<8.2f} ({percentage:.1f}%)")


def visualize_expenses(expenses):
    """Display a pie chart and bar graph of category spending."""
    if not expenses:
        print("\nNo expense data to visualize.")
        return

    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure(figsize=(10, 5))

    # Pie Chart
    plt.subplot(1, 2, 1)
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Spending Distribution")

    # Bar Chart
    plt.subplot(1, 2, 2)
    plt.bar(categories, amounts, color="skyblue")
    plt.xlabel("Categories")
    plt.ylabel("Amount ($)")
    plt.title("Category Totals")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()


def main():
    expenses = load_expenses()

    while True:
        print("\n==============================")
        print(" Personal Expense Tracker ")
        print("==============================")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. Generate Report")
        print("4. Visualize Expenses (Chart)")
        print("5. Save and Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            generate_report(expenses)
        elif choice == "4":
            visualize_expenses(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()