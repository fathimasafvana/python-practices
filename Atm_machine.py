balance = 20000
count = 0

print("Welcome to Mini ATM!")

while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("current Balance: ₹", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            count = count + 1
            print("amount deposited successfully!")
            print("aurrent Balance: ", balance)
        else:
            print("invalid deposit amount!")

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("invalid withdrawal amount!")

        elif amount <= balance:
            balance = balance - amount
            count = count + 1
            print("Amount withdrawn successfully!")
            print("Current Balance: ₹", balance)

        else:
            print("insufficient balance!")

    elif choice == 4:
        print("thank you for using atm")
        print("total successful transactions:", count)
        break

    else:
        print("invalid choice ")