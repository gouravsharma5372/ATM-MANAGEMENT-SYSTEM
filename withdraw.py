from utils import balance

def withdraw_amt():
    global balance
    print(f"Current Balance: ₹{balance}")

    if balance == 0:
        print("Not enough funds. Your account is empty right now 😅\n")
    else :
        amt=int(input("Enter the amount to withdraw: ₹"))
        if amt <= balance:
            balance = balance - amt
            print(f"{amt} is deducted.")
            print(f"Updated Balance: ₹{balance}")
        else: 
            print("Insufficient balance....")