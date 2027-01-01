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


print("Welcome to the Budget Tracker!")

while True:
    show_menu()

    choice = input("Choose an option: ")

    if choice == "1":
        print("Add income selected - coming soon")
    elif choice == "2":
        print("Add expense selected - coming soon")
    elif choice == "3":
        print("List transactions selected - coming soon")
    elif choice == "4":
        print("Show summary selected - coming soon")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")