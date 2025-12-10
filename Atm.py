balance = 5000

print("1. Check Balance")
print("2. Withdraw")
print("3. Deposit")

choice = int(input("Enter Choice: "))

if choice == 1:
    print("Your Balance =", balance)

elif choice == 2:
    amount = int(input("Enter Withdraw Amount: "))
    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")

elif choice == 3:
    amount = int(input("Enter deposit amount: "))
    balance += amount
    print("Deposit Successful")
    print("Updated Balance:", balance)

else:
    print("Invalid choice")
