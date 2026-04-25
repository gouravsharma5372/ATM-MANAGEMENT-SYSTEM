from utils import balance

def deposit_amt():
    global balance

    amt = int(input("Enter the amount you want to add: ₹ "))
    balance = balance + amt

    print("Deposit completed successfully! Thank you for your deposit.")
    print("Your Available Balance is: ₹", balance)