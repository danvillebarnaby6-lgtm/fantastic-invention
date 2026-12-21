# Name: Danville Barnaby
# Assignment: Final Project - Mini Banking System

# Reflection:

# What I liked:
# I liked creating a banking system that allows users
# to deposit money, withdraw money, check their balance,
# and view their transaction history. I also liked
# seeing how Python can be used in real-life situations.

# What I struggled with:
# I struggled with organizing the functions, getting
# the indentation correct, and formatting the
# transaction history. I also had difficulty making
# sure the program handled invalid inputs correctly.

# Semester Reflection:
# During this semester, I learned how to use Python
# to create different programs. I learned about variables,
# data types, arithmetic calculations, if and else
# statements, loops, functions, lists, string methods,
# and file handling. The compound interest assignment
# helped me understand how to calculate interest.
# The temperature converter helped me understand
# conditional statements and calculations. The grade
# analyzer helped me understand loops and working with
# numbers. The paint estimator helped me practice
# calculations and user input. Learning about lists
# helped me store transaction history, while file
# handling helped me understand how to save information
# to a text file. All these assignments helped prepare
# me for this final project. I now have a better
# understanding of Python and feel more confident
# writing and debugging programs.

#Function to validate numeric input
def PromptForInput(sPromptDB):
    while True:
        try:
            fAmountDB = float(input(sPromptDB))

            if fAmountDB > 0:
                return fAmountDB
            else:
                print("Enter a number that is > 0")

        except ValueError:
            print("Enter a number that is > 0")


# Function to deposit money
def Deposit(fBalanceDB, lstHistoryDB):

    fAmountDB = PromptForInput("Enter deposit amount: ")

    fBalanceDB = fBalanceDB + fAmountDB

    lstHistoryDB.append(["Deposited:", fAmountDB])

    print(f"Deposit successful! New balance: $ {fBalanceDB:,.2f}")

    return fBalanceDB


# Function to withdraw money
def Withdraw(fBalanceDB, lstHistoryDB):

    fAmountDB = PromptForInput("Enter withdrawal amount: ")

    if fAmountDB > fBalanceDB:
        print("Insufficient funds.")

    else:
        fBalanceDB = fBalanceDB - fAmountDB

        lstHistoryDB.append(["Withdrew:", fAmountDB])

        print(f"Withdrawal successful! New balance: $ {fBalanceDB:,.2f}")

    return fBalanceDB


# Function to check account balance
def CheckBalance(fBalanceDB):

    print(f"Your current balance is: $ {fBalanceDB:,.2f}")


# Function to display transaction history
def TransactionHistory(lstHistoryDB):

    print("Transaction History:")
    print("+" + "-" * 32 + "+")

    if len(lstHistoryDB) == 0:
        print("|" + "No transactions.".ljust(32) + "|")

    else:
        for lstTransactionDB in lstHistoryDB:

            sTypeDB = lstTransactionDB[0]
            fAmountDB = lstTransactionDB[1]

            print(f"| {sTypeDB:<15} $ {fAmountDB:>12,.2f} |")

    print("+" + "-" * 32 + "+")


# Function to calculate and apply monthly interest
def InterestApplication(fBalanceDB, lstHistoryDB):

    if fBalanceDB == 0:
        print("Balance is 0. No interest will be calculated.")

    else:
        fRateDB = PromptForInput("Enter interest rate: ")

        fInterestDB = fBalanceDB * (fRateDB / 100 / 12)

        fBalanceDB = fBalanceDB + fInterestDB

        lstHistoryDB.append(["Interest:", fInterestDB])

        print(f"Interest applied: {fInterestDB:,.2f}! New balance: $ {fBalanceDB:,.2f}")

    return fBalanceDB


# Function to create a bank statement
def ProduceStatement(lstHistoryDB, fBalanceDB):

    fileStatementDB = open("dbBankStatements.txt", "w")

    fileStatementDB.write("Danville Barnaby's Bank Statement\n")
    fileStatementDB.write("-" * 34 + "\n")

    if len(lstHistoryDB) == 0:
        fileStatementDB.write("No transactions.\n")

    else:
        for lstTransactionDB in lstHistoryDB:

            sTypeDB = lstTransactionDB[0]
            fAmountDB = lstTransactionDB[1]

            fileStatementDB.write(
                f"{sTypeDB:<15} $ {fAmountDB:>12,.2f}\n"
            )

    fileStatementDB.write("-" * 34 + "\n")

    fileStatementDB.write(
        f"Ending balance: $ {fBalanceDB:,.2f}\n"
    )

    fileStatementDB.close()


# Initialize variables
fBalanceDB = 0.0
lstHistoryDB = []
sOptionDB = ""


# Main program loop
while sOptionDB != "6":

    print()
    print("Welcome to Danville Barnaby's Python Mini Banking System")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. View Transaction History")
    print("5. Calculate and Apply Interest")
    print("6. Exit")

    sOptionDB = input("Choose an option (1-6): ").strip()

    if sOptionDB == "1":

        fBalanceDB = Deposit(fBalanceDB, lstHistoryDB)

    elif sOptionDB == "2":

        fBalanceDB = Withdraw(fBalanceDB, lstHistoryDB)

    elif sOptionDB == "3":

        CheckBalance(fBalanceDB)

    elif sOptionDB == "4":

        TransactionHistory(lstHistoryDB)

    elif sOptionDB == "5":

        fBalanceDB = InterestApplication(fBalanceDB, lstHistoryDB)

    elif sOptionDB == "6":

        ProduceStatement(lstHistoryDB, fBalanceDB)

        print("Thank you for using the banking system and Statement Generated. Goodbye!")

    else:

        print("Invalid option. Please choose 1-6.")
