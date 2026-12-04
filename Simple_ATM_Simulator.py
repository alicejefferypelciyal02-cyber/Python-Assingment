
balance = 5000
correct_pin = 1234

def check_balance():
    print("Available Balance:", balance)

def deposit():
    global balance
    amount = float(input("Enter deposit amount: "))
    if amount > 0:
        balance += amount
        print("Amount deposited successfully!")
    else:
        print("Invalid amount")

def withdraw():
    global balance
    amount = float(input("Enter withdrawal amount: "))
    if amount > 0 and amount <= balance:
        balance -= amount
        print("Please collect your cash")
    else:
        print("Insufficient balance or invalid amount")

pin = int(input("Enter your PIN: "))

if pin == correct_pin:
    print("Login Successful!")

    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()
        elif choice == 2:
            deposit()
        elif choice == 3:
            withdraw()
        elif choice == 4:
            print("Thank you!")
            break
        else:
            print("Invalid choice")

else:
    print("Incorrect PIN")
