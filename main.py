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


print("Welcome to the Budget Tracker!")

while True:
    show_menu()

    choice = input("Choose an option: ")

    if choice == "1":
        add_income()                                 
    elif choice == "2":
        add_expense()                                
    elif choice == "3":
        print("List transactions selected - coming soon")
    elif choice == "4":
        print("Show summary selected - coming soon")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")