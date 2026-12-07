import csv
import pandas as pd
import matplotlib.pyplot as plt
with open("account.csv", "w", newline="") as f:
    csv.writer(f).writerow(["PIN", "Name", "Balance"])
    csv.writer(f).writerow(["1234", "Rahul", 10000])

balance = 10000
pin = input("Enter PIN: ")

if pin == "1234":
    print("Welcome Rahul!")

    while True:
        print("\n1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. History")
        print("5. Analysis")
        print("6. Exit")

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
                print(df)
            except FileNotFoundError:
                print("No transactions found!")

        elif choice == "5":
            try:
                df = pd.read_csv("transactions.csv")
                print(df.groupby("Type")["Amount"].sum())
                df.groupby("Type")["Amount"].sum().plot(kind="bar")
                plt.title("ATM Transaction Analysis")
                plt.ylabel("Amount")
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
