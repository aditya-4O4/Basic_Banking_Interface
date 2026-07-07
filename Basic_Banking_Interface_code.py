def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")


def deposit():
    amount = float(input("Enter an amount to be deposited: "))
    if amount <= 0:
        print("Please enter a valid amount")
        return 0
    print(f"${amount:.2f} deposited successfully")
    return amount


def withdraw(balance):
    amount = float(input("Enter amount to be withdrawn: "))
    if amount <= 0:
        print("Amount must be greater than 0")
        return 0
    if amount > balance:
        print("Insufficient fund")
        return 0
    print(f"${amount:.2f} withdrawn successfully")
    return amount


def simple_interest():
    print("--- Simple Interest Calculator ---")
    p = float(input("Enter principal amount: "))
    r = float(input("Enter rate of interest (%): "))
    t = float(input("Enter time (years): "))

    si = (p * r * t) / 100
    print(f"Simple Interest: ${si:.2f}")
    print(f"Total Amount: ${p + si:.2f}")


def compound_interest():
    print("--- Compound Interest Calculator ---")
    p = float(input("Enter principal amount: "))
    r = float(input("Enter rate of interest (%): "))
    t = float(input("Enter time (years): "))

    amount = p * (1 + r / 100) ** t
    ci = amount - p

    print(f"Compound Interest: ${ci:.2f}")
    print(f"Total Amount: ${amount:.2f}")


def loan_calculator():
    print("--- Loan Repayment Calculator ---")
    p = float(input("Enter loan amount: "))
    r = float(input("Enter annual interest rate (%): "))
    t = float(input("Enter loan duration (years): "))

    interest = (p * r * t) / 100
    total_amount = p + interest
    monthly_payment = total_amount / (t * 12)

    print(f"Total Interest: ${interest:.2f}")
    print(f"Total Amount to Pay: ${total_amount:.2f}")
    print(f"Monthly Payment: ${monthly_payment:.2f}")


def main():
    balance = 0
    is_running = True

    while is_running:
        print("===== Banking Program =====")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Simple Interest Calculator")
        print("5. Compound Interest Calculator")
        print("6. Loan Repayment Calculator")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            simple_interest()
        elif choice == '5':
            compound_interest()
        elif choice == '6':
            loan_calculator()
        elif choice == '7':
            is_running = False
        else:
            print("That is not a valid choice")

    print("Thank you for using the banking with us")


if __name__ == "__main__":
    main()
    
