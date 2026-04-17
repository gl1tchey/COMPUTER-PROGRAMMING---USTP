import sys
import os

balance = 1000.00

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def format_currency(amount):
    return f"P{amount:,.2f}"

def get_user_amount():
    try:
        return float(input("Enter amount to withdraw: "))
    except ValueError:
        print("Error: Invalid input. Please enter a numerical value.")
        return None

def handle_insufficient_funds():
    print("Error: Insufficient funds.")
    print("Options: [R]etry | [B]alance | [E]xit")
    
    choice = input("> ").lower()
    if choice == 'e':
        sys.exit()
    elif choice == 'b':
        print(f"Current Balance: {format_currency(balance)}")

def process_transaction():
    global balance
    amount = get_user_amount()
    
    if amount is None: 
        return

    if amount <= 0:
        print("Error: Please enter a positive amount.")
        return

    if amount > balance:
        handle_insufficient_funds()
        return

    balance -= amount
    print(f"Success! You withdrew {format_currency(amount)}.")

def main():
    while True:
        clear_screen()
        print("--- Simple Withdrawal System ---")
        print("\n1. Withdraw | 2. Balance | 3. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            clear_screen()
            process_transaction()
            input("\nPress Enter to continue...")
        elif choice == '2':
            clear_screen()
            print(f"Current Balance: {format_currency(balance)}")
            input("\nPress Enter to continue...")
        elif choice == '3':
            print("Session ended. Goodbye.")
            break
        else:
            print("Invalid selection.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()