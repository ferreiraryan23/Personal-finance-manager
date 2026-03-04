statement = []

def add_transaction():
    trans_type = input("Enter type (income/ expense): ").strip().lower()
    description = input("Enter description: ")
    
    try:
        value = float(input("Enter value: "))
        
        if trans_type in ["income", "expense"]:
            statement.append([trans_type, description, value])
            print(f"{trans_type.capitalize()} added successfully!\n")
        else:
            print("Invalid type! Please enter 'income' or 'expense'.\n")
    except ValueError:
        print("Invalid value! Please enter a number.\n")

def show_statement():
    if not statement:
        print("No transactions recorded.\n")
        return

    print("\n===== Statement =====")
    for transaction in statement:
        trans_type, description, value = transaction
        print(f"{trans_type.capitalize()}: {description} - $ {value:.2f}")
    print("=====================\n")

def display_balance():
    balance = 0
    for transaction in statement:
        trans_type, _, value = transaction
        if trans_type == "income":
            balance += value
        elif trans_type == "expense":
            balance -= value

    print(f"\nCurrent Balance: $ {balance:.2f}\n")