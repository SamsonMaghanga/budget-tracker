# Budget Tracker: a simple menu program to record income and expenses

class Transaction:
    """One income or expense."""

    def __init__(self, date, amount, category, description, ttype):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description
        self.type = ttype


class BudgetTracker:
    """Hold all transactions and work with them."""

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        """Add one transaction to the list."""
        self.transactions.append(transaction)

    def list_transactions(self):
        """Print every transaction."""
        if len(self.transactions) == 0:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print(t.date, t.type, t.amount, t.category, t.description)


    def show_summary(self):
        """Print total income, total expenses and balance."""
        income = 0
        expenses = 0

        for t in self.transactions:
            if t.type == "income":
                income = income + t.amount
            else:
                expenses = expenses + t.amount

        print("Total income:", income)
        print("Total expenses:", expenses)
        print("Balance:", income - expenses)


def show_menu():
    """Print the menu options."""
    print()
    print("1) Add income")
    print("2) Add expense")
    print("3) List transactions")
    print("4) Show summary")
    print("0) Exit")
    print()


def get_amount():                                            
    """Ask until the user types a positive number, then return it."""
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                return amount
            print("Amount must be more than 0.")
        except ValueError:
            print("Please enter a number.")


def add_income(transactions):                                
    """Ask for the income details and add them to the list."""
    date = input("Date (YYYY-MM-DD): ")
    amount = get_amount()
    category = input("Category: ")
    description = input("Description: ")

    transaction = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "income"
    }
    transactions.append(transaction)
    print("Income added.")


def add_expense(transactions):
    """Ask for the expense details and add them to the list."""
    date = input("Date (YYYY-MM-DD): ")
    amount = get_amount()
    category = input("Category: ")
    description = input("Description: ")

    transaction = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "expense"
    }
    transactions.append(transaction)
    print("Expense added.")


def list_transactions(transactions):
    """Print every transaction in the list."""
    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        for t in transactions:
            print(t["date"], t["type"], t["amount"], t["category"], t["description"])


def show_summary(transactions):
    """Print total income, total expenses and balance."""
    income = 0
    expenses = 0

    for t in transactions:
        if t["type"] == "income":
            income = income + t["amount"]
        else:
            expenses = expenses + t["amount"]

    print("Total income:", income)
    print("Total expenses:", expenses)
    print("Balance:", income - expenses)


def get_choice(prompt):
    """Ask the user for a menu choice and return it."""
    return input(prompt)


def main():
    """Run the menu loop until the user chooses Exit."""
    transactions = []                                        
    print("Welcome to the Budget Tracker!")

    while True:
        show_menu()

        choice = get_choice("Choose an option: ")

        if choice == "1":
            add_income(transactions)                         
        elif choice == "2":
            add_expense(transactions)
        elif choice == "3":
            list_transactions(transactions)
        elif choice == "4":
            show_summary(transactions)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")


main()