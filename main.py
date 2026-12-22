# Shows the welcome message and menu for the Budget Tracker

print("Welcome to the Budget Tracker!")
print()
print("1) Add income")
print("2) Add expense")
print("3) List transactions")
print("4) Show summary")
print("0) Exit")
print()

choice = input("Choose an otion:")

if choice == "1": 
    print("Add income selected - coming soon")
elif choice == "2":
    print("Add expense selected - coming soon")
elif choice == "3":
    print("List transactions selected - coming soon")
elif choice == "4":
    print("Show summary selected - coming soon")
elif choice == "0":
    print(Goodbye!")
alse:
    print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")
