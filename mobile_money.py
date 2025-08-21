# Mobile Money Simulation (Structured Programming Style)

balance = 50000  # initial balance (UGX)

def show_menu():
    print("\n===== Mobile Money Menu =====")
    print("1. Send Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

def send_money():
    global balance
    amount = int(input("Enter amount to send: "))
    if amount <= balance:
        number = input("Enter recipient number: ")
        balance -= amount
        print(f"✅ Sent {amount} UGX to {number}. New balance: {balance}")
    else:
        print("❌ Insufficient balance!")

def withdraw_money():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print(f"✅ Withdrawn {amount} UGX. New balance: {balance}")
    else:
        print("❌ Insufficient balance!")

def check_balance():
    print(f"💰 Current Balance: {balance} UGX")

# Main loop
while True:
    show_menu()
    choice = input("Choose an option: ")
    if choice == "1":
        send_money()
    elif choice == "2":
        withdraw_money()
    elif choice == "3":
        check_balance()
    elif choice == "4":
        print("👋 Exiting Mobile Money. Goodbye!")
        break
    else:
        print("❌ Invalid choice, try again!")
