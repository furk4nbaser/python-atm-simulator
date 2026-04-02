def atm_simulator():
    balance = 1000  
    while True:
        print("\nWelcome to the Virtual ATM!")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            print(f"Your balance is ${balance}.")
        
        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount > 0:
                    balance += amount
                    print(f"Deposit successful! Your new balance is ${balance}.")
                else:
                    print("Please enter a positive amount.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
        
        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount > balance:
                    print("Insufficient funds.")
                elif amount <= 0:
                    print("Please enter a positive amount.")
                else:
                    balance -= amount
                    print(f"Withdrawal successful! Your new balance is ${balance}.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
        
        elif choice == "4":
            print("Thank you for using the Virtual ATM. Goodbye!")
            break
        
        else:
            print("Invalid option. Please choose a valid option.")

atm_simulator()
