from app import(
    add_transaction,
    show_statement,
    display_balance,
    statement,
)

def main_menu():
    while True:
        print("===== Main Menu =====")
        print("1 - Add Transaction")
        print("2 - View Statement")
        print("3 - View Balance")
        print("4 - Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            show_statement()
        elif choice == "3":
            display_balance()
        elif choice == "4":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid option! Please try again.\n")

if __name__ == "__main__":
    main_menu()