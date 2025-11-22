from ATM_Ecept import DepositError, WithdrawError, InSuffFundError
from ATM_Menu import menu
from ATM_operations import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter UR choice: "))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDon't try to Deposit -VE / ZERO Values--try again")
                except ValueError:
                    print("\tDon't try to deposit alnums,strs and symbols")
            case 2:
                try:
                    withdraw()
                except WithdrawError:
                    print("\tDon't try to withdraw Non-Numerical Values--try again")
                except InSuffFundError:
                    print("\tUr Account Does not have sufficient funds--read python notes")
                except ValueError:
                    print("\tDon't try to withdraw alnums,strs and symbols")

            case 3:
                balenq()
            case 4:
                print("\tThx for Using this Project")
                break
            case _:
                print("\tUR Selection of Operation is wrong-try again")
    except ValueError:
        print("\tDon't enter alnums,strs and symbols for Choice")