import csv
import pandas as pd
import matplotlib.pyplot as plt

# Create account.csv
with open("account.csv", "w", newline="") as f:
    csv.writer(f).writerow(["PIN", "Name", "Balance"])
    csv.writer(f).writerow(["1234", "Rahul", 10000])

# Initialize transactions.csv with headers
with open("transactions.csv", "w", newline="") as f:
    csv.writer(f).writerow(["Type", "Amount"])

balance = 10000
pin = input("Enter PIN: ")

if pin == "1234":
    print("Welcome Rahul!")

    while True:
        print("\n1. Balance\n2. Deposit\n3. Withdraw\n4. History\n5. Analysis\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance: Rs.", balance)

        elif choice == "2":
            amount = float(input("Deposit amount: "))
            if amount > 0:
                balance += amount
                print("Deposited! Balance:", balance)
                with open("transactions.csv", "a", newline="") as f:
                    csv.writer(f).writerow(["Deposit", amount])
            else:
                print("Invalid amount!")

        elif choice == "3":
            amount = float(input("Withdraw amount: "))
            if 0 < amount <= balance:
                balance -= amount
                print("Collect cash! Balance:", balance)
                with open("transactions.csv", "a", newline="") as f:
                    csv.writer(f).writerow(["Withdraw", amount])
            else:
                print("Invalid amount or insufficient balance!")

        elif choice == "4":
            try:
                df = pd.read_csv("transactions.csv")
                print("\n--- Transaction History ---")
                print(df)
            except FileNotFoundError:
                print("No transactions found!")

        elif choice == "5":
            try:
                df = pd.read_csv("transactions.csv")
                if df.empty:
                    print("No transactions available!")
                else:
                    summary = df.groupby("Type")["Amount"].sum()
                    print("\n--- Summary ---")
                    print(summary)
                    summary.plot(kind="bar", color=["green", "red"])
                    plt.title("ATM Transaction Analysis")
                    plt.ylabel("Amount")
                    plt.xlabel("Transaction Type")
                    plt.tight_layout()
                    plt.show()
            except (FileNotFoundError, pd.errors.EmptyDataError):
                print("No transactions available!")

        elif choice == "6":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice!")
else:
    print("Incorrect PIN!")
