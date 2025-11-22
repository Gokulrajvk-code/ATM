from ATM_Ecept import DepositError,WithdrawError,InSuffFundError
bal=500.0
def deposit():
    damt=float(input("Enter UR Deposit Amount:")) # possibility of raising ValueError
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\tUR Account xxxxxxxx123 Credited with INR:{}".format(damt))
        print("\tNow Current Bal in Account xxxxxxxx123 after deposit INR:{}".format(bal))
def withdraw():
    global bal
    wamt = float(input("Enter UR Withdraw Amount:"))  # possibility of raising ValueError
    if(wamt<=0):
        raise WithdrawError
    elif((wamt+500)>bal):
        raise InSuffFundError
    else:
        bal=bal-wamt
        print("\tUR Account xxxxxxxx123 Debitted with INR:{}".format(wamt))
        print("\tNow Current Bal in Account xxxxxxxx123 after withdraw INR:{}".format(bal))

def balenq():
    print("\tNow Current Bal in Account xxxxxxxx123 INR:{}".format(bal))