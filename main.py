from bank import Bank

bank = Bank()

while True:
    print("\n1.Create account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Show accounts")
    print("5.Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Owner name: ")
        bank.create_account(name)

    elif choice == "2":
        name = input("Owner: ")
        acc = bank.find_account(name)
        if acc:
            amount = int(input("Amount: "))
            acc.deposit(amount)
            bank.save()

    elif choice == "3":
        name = input("Owner: ")
        acc = bank.find_account(name)
        if acc:
            amount = int(input("Amount: "))
            acc.withdraw(amount)
            bank.save()

    elif choice == "4":
        for acc in bank.accounts:
            print(acc.owner, acc.balance)

    elif choice == "5":
        break
