from showbalance import avl_balance
from withdraw import withdraw_amt
from deposit import deposit_amt
from statement import acc_statement

def atm():
    while True:
        print("\n--- Welcome to ATM Service ---")
        print("Please choose an option:")
        print("\n1 Check balance:")
        print("\n2 Withdraw money:")
        print("\n3 Deposit money:")
        print("\n4 View statement:")
        print("\n5 Exit.\n")
        
        user_choice = input("Your choice: ")        

        if user_choice.isdigit():
            user_choice = int(user_choice)
            if user_choice == 1:
                avl_balance()
            elif user_choice == 2:
                withdraw_amt()            
            elif user_choice == 3:
                deposit_amt()
            elif user_choice == 4:
                acc_statement()
            elif user_choice == 5:
                print("Thank You for using our ATM 😊")
                break
            else:
                print("Invalid option. Please choose a number between 1 and 5.")
        else: print("Please enter a valid number only!")

atm()       