# simple atm

balance = 1000

while True:
    print("\nATM Menu")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Balance: ", balance)

    if choice == "2":
        amount = int(input("Enter your deposit amount: "))
        balance += amount
        print("You Deposited: ", amount)
        print("Your Balance is now: ", balance)

    if choice == "3":
        amount = int(input("Enter your withdraw amount: "))
        balance -= amount
        print("You Withdrawn: ", amount)
        print("Your Balance is now: ", balance)

    if choice == "4":
        print("Thank you for using this ATM")
        break
