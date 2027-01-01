# Shows the Budget Tracker menu until the user chooses Exit


def show_menu():
    """Print the menu options."""
    print()
    print("1) Add income")
    print("2) Add expense")
    print("3) List transactions")
    print("4) Show summary")
    print("0) Exit")
    print()


def add_income():                                    
    """Handle the Add income option."""
    print("Add income selected - coming soon")


def add_expense():                                   
    """Handle the Add expense option."""
    print("Add expense selected - coming soon")


def list_transactions():
    """Handle the List transactions option."""
    print("List transactions selected - coming soon")


def show_summary():
    """Handle the Show summary."""
    print("Show summary selected - coming soon")


def get_choice(prompt):
    """Ask the user for a menu choice and return it."""
    return input(prompt)


def main():
    """Run the menu loop until the user chooses Exit."""
    print("Welcome to the Budget Tracker!")

    while True:
        show_menu()

        choice = get_choice("Choose an option: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            list_transactions()
        elif choice == "4":
            show_summary()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")


main()