"""
Advanced Banking System
A feature-rich banking simulation with multiple user accounts, 
transaction history, and data persistence using JSON files.
"""

import json
import os
from datetime import datetime

# File to store account data
DATA_FILE = "bank_accounts.json"

def load_accounts():
    """
    Load accounts from JSON file.
    
    Returns:
        dict: Dictionary of user accounts or empty dict if file doesn't exist
    """
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    return {}

def save_accounts(accounts):
    """
    Save accounts to JSON file.
    
    Args:
        accounts (dict): Dictionary of user accounts to save
    """
    with open(DATA_FILE, 'w') as file:
        json.dump(accounts, file, indent=4)

def create_account():
    """
    Create a new bank account.
    
    Returns:
        str: Username of created account, or None if creation failed
    """
    print("\n" + "=" * 40)
    print("CREATE NEW ACCOUNT")
    print("=" * 40)
    
    # Get username from user
    username = input("Choose a username: ").strip()
    accounts = load_accounts()
    
    # Check if username already exists in the system
    if username in accounts:
        print("Username already exists! Please try again.")
        return None
    
    # Get and validate PIN (must be exactly 4 digits)
    while True:
        pin = input("Choose a 4-digit PIN: ").strip()
        if pin.isdigit() and len(pin) == 4:
            confirm_pin = input("Confirm PIN: ").strip()
            if pin == confirm_pin:
                break  # PIN confirmed successfully
            else:
                print("PINs don't match!")
        else:
            print("PIN must be exactly 4 digits!")
    
    # Get initial deposit amount with error handling
    try:
        initial_deposit = float(input("Initial deposit amount: $"))
        if initial_deposit < 0:
            print("Initial deposit cannot be negative. Setting to $0.")
            initial_deposit = 0
    except ValueError:
        print("Invalid amount. Setting initial deposit to $0.")
        initial_deposit = 0
    
    # Create new account dictionary with user data
    accounts[username] = {
        "pin": pin,  # Store PIN for authentication
        "balance": initial_deposit,  # Current account balance
        "transaction_history": [  # List of all transactions
            {
                "type": "Account Created",
                "amount": initial_deposit,
                "balance": initial_deposit,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        ]
    }
    
    # Save to file
    save_accounts(accounts)
    print(f"\nAccount created successfully! Welcome {username}!")
    return username

def login():
    """
    Login to existing account.
    
    Returns:
        str: Username if login successful, None if failed
    """
    print("\n" + "=" * 40)
    print("LOGIN TO YOUR ACCOUNT")
    print("=" * 40)
    
    # Get username
    username = input("Username: ").strip()
    accounts = load_accounts()
    
    # Check if account exists
    if username not in accounts:
        print("Account not found! Please create an account first.")
        return None
    
    # PIN verification with 3 attempts limit
    attempts = 3
    while attempts > 0:
        pin = input("Enter PIN: ").strip()
        if pin == accounts[username]["pin"]:
            print(f"\nWelcome back, {username}!")
            return username  # Login successful
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Invalid PIN. {attempts} attempts remaining.")
            else:
                print("Too many failed attempts. Please try again later.")
                return None  # Login failed after 3 attempts
    
    return None

def add_transaction(accounts, username, trans_type, amount, new_balance):
    """
    Add a transaction to user's history.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
        trans_type (str): Type of transaction (Deposit, Withdrawal, etc.)
        amount (float): Transaction amount
        new_balance (float): Balance after transaction
    """
    # Create transaction record with timestamp
    transaction = {
        "type": trans_type,
        "amount": amount,
        "balance": new_balance,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    # Add to user's transaction history
    accounts[username]["transaction_history"].append(transaction)
    # Save changes to file immediately
    save_accounts(accounts)

def check_balance(accounts, username):
    """
    Display current balance for the user.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
    """
    balance = accounts[username]["balance"]
    print(f"\nYour current balance is: ${balance:.2f}")

def deposit(accounts, username, amount):
    """
    Add money to user's balance.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
        amount (float): Amount to deposit
    
    Returns:
        bool: True if deposit successful, False otherwise
    """
    # Validate amount is positive
    if amount > 0:
        # Update balance
        accounts[username]["balance"] += amount
        # Record transaction
        add_transaction(accounts, username, "Deposit", amount, accounts[username]["balance"])
        print(f"Deposited: ${amount:.2f}")
        return True
    else:
        print("Invalid amount. Please enter a positive number.")
        return False

def withdraw(accounts, username, amount):
    """
    Remove money from user's balance if sufficient funds exist.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
        amount (float): Amount to withdraw
    
    Returns:
        bool: True if withdrawal successful, False otherwise
    """
    # Validate amount is positive
    if amount <= 0:
        print("Invalid amount. Please enter a positive number.")
        return False
    
    # Check for sufficient funds
    if amount <= accounts[username]["balance"]:
        # Update balance
        accounts[username]["balance"] -= amount
        # Record transaction
        add_transaction(accounts, username, "Withdrawal", amount, accounts[username]["balance"])
        print(f"Withdrew: ${amount:.2f}")
        return True
    else:
        print(f"Insufficient funds! You only have ${accounts[username]['balance']:.2f}")
        return False

def show_transaction_history(accounts, username):
    """
    Display all transaction history for the user.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
    """
    history = accounts[username]["transaction_history"]
    
    print("\n" + "=" * 60)
    print("TRANSACTION HISTORY")
    print("=" * 60)
    
    # Check if any transactions exist
    if not history:
        print("No transactions yet.")
        return
    
    # Display each transaction in reverse chronological order (newest first)
    for trans in reversed(history):
        print(f"{trans['timestamp']} | {trans['type']:12} | ${trans['amount']:8.2f} | Balance: ${trans['balance']:.2f}")
    
    print("=" * 60)

def transfer_money(accounts, from_user):
    """
    Transfer money from one account to another.
    
    Args:
        accounts (dict): All accounts data
        from_user (str): Username of sender
    """
    print("\n" + "-" * 40)
    print("TRANSFER MONEY")
    print("-" * 40)
    
    # Get recipient username
    to_user = input("Enter recipient's username: ").strip()
    
    # Validate recipient exists
    if to_user not in accounts:
        print("Recipient account not found!")
        return
    
    # Prevent self-transfer
    if to_user == from_user:
        print("Cannot transfer to yourself!")
        return
    
    # Get and validate transfer amount
    try:
        amount = float(input("Enter amount to transfer: $"))
        if amount <= 0:
            print("Amount must be positive!")
            return
        
        # Check if sender has sufficient funds
        if amount > accounts[from_user]["balance"]:
            print(f"Insufficient funds! You only have ${accounts[from_user]['balance']:.2f}")
            return
        
        # Process the transfer (deduct from sender)
        accounts[from_user]["balance"] -= amount
        # Add to recipient
        accounts[to_user]["balance"] += amount
        
        # Record transaction for sender (negative amount indicates money sent)
        add_transaction(accounts, from_user, f"Transfer to {to_user}", -amount, accounts[from_user]["balance"])
        # Record transaction for recipient (positive amount indicates money received)
        add_transaction(accounts, to_user, f"Transfer from {from_user}", amount, accounts[to_user]["balance"])
        
        print(f"\nSuccessfully transferred ${amount:.2f} to {to_user}!")
        
    except ValueError:
        print("Invalid amount!")

def change_pin(accounts, username):
    """
    Change user's account PIN after verifying current PIN.
    
    Args:
        accounts (dict): All accounts data
        username (str): Username of the account owner
    """
    print("\n" + "-" * 40)
    print("CHANGE PIN")
    print("-" * 40)
    
    # Verify current PIN first (security measure)
    current_pin = input("Enter current PIN: ").strip()
    
    if current_pin != accounts[username]["pin"]:
        print("Invalid current PIN!")
        return
    
    # Get and confirm new PIN
    while True:
        new_pin = input("Enter new 4-digit PIN: ").strip()
        if new_pin.isdigit() and len(new_pin) == 4:
            confirm_pin = input("Confirm new PIN: ").strip()
            if new_pin == confirm_pin:
                # Update PIN and save to file
                accounts[username]["pin"] = new_pin
                save_accounts(accounts)
                print("PIN changed successfully!")
                break
            else:
                print("PINs don't match!")
        else:
            print("PIN must be exactly 4 digits!")

def get_user_choice():
    """
    Display main banking menu and get user's choice.
    
    Returns:
        int: User's menu choice (1-7)
    """
    print("\n" + "=" * 40)
    print("BANKING MENU")
    print("=" * 40)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Transaction History")
    print("6. Change PIN")
    print("7. Logout")
    print("=" * 40)
    
    # Validate user input
    while True:
        choice = input("Enter your choice (1-7): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 7:
            return int(choice)
        print("Invalid choice. Please enter 1-7.")

def banking_session(username):
    """
    Main banking session loop after successful login.
    
    Args:
        username (str): Logged-in username
    """
    # Load latest account data
    accounts = load_accounts()
    
    # Main session loop
    while True:
        choice = get_user_choice()
        
        # Process user's menu choice
        if choice == 1:
            check_balance(accounts, username)
        
        elif choice == 2:
            try:
                amount = float(input("Enter deposit amount: $"))
                deposit(accounts, username, amount)
            except ValueError:
                print("Invalid amount!")
        
        elif choice == 3:
            try:
                amount = float(input("Enter withdrawal amount: $"))
                withdraw(accounts, username, amount)
            except ValueError:
                print("Invalid amount!")
        
        elif choice == 4:
            transfer_money(accounts, username)
        
        elif choice == 5:
            show_transaction_history(accounts, username)
        
        elif choice == 6:
            change_pin(accounts, username)
        
        elif choice == 7:
            print("\nLogging out...")
            print(f"Thank you for banking with us, {username}!")
            break
        
        # Save changes to file after each transaction for data persistence
        save_accounts(accounts)

def main():
    """
    Main program entry point.
    Handles initial menu and program flow.
    """
    print("\n" + "=" * 40)
    print("ADVANCED BANKING SYSTEM")
    print("=" * 40)
    
    # Main program loop
    while True:
        print("\n1. Login")
        print("2. Create New Account")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            # Attempt to login
            username = login()
            if username:
                # Start banking session if login successful
                banking_session(username)
        
        elif choice == "2":
            # Create new account
            create_account()
        
        elif choice == "3":
            # Exit program
            print("\nThank you for using Advanced Banking System!")
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

# Program entry point
if __name__ == "__main__":
    main()