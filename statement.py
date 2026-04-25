from utils import *
from deposit import deposit_amt
from withdraw import withdraw_amt

def acc_statement():
    global balance
    print("\n--- Account Details ---")
    if len(transactions) == 0 : 
        print("No transactions history found.")
        print("(Perform deposit/withdraw first to see the statement.")
    else:
        balance += amt
        transactions.append(f"Deposited ₹{amt} | Balance: ₹{balance}")
        if amt <= balance:
            balance -= amt
            transactions.append(f"Deducted ₹{amt} | Balance: ₹{balance}")
        else:
            print("Insufficient balance.")
    print(f"\nRemaining Balance: ₹{balance}")