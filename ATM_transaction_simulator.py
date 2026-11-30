print("===== WELCOME TO PYTHON ATM =====")

balance = 10000

print("\n1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

choice = int(input("\nEnter your choice: "))

if choice == 1:
    print("Available Balance:", balance)

elif choice == 2:
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Deposit Successful!")
        print("Updated Balance:", balance)
    else:
        print("Invalid Amount")

elif choice == 3:
    amount = int(input("Enter withdrawal amount: "))

    if amount > 0:
        if amount <= balance:
            balance = balance - amount
            print("Withdrawal Successful!")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance")
    else:
        print("Invalid Amount")

else:
    print("Invalid Choice")

print("\nThank you for using Python ATM!")
