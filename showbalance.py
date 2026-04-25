from utils import balance
def avl_balance():
    global balance
    if balance == 0:
        print(f"Current Balance = ₹{balance}, Your account is empty right now 😅\n")
    else:
        print(f"Your Available balance is: ₹{balance}")
        