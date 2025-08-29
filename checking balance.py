users=[]
pins=[]
balances=[]
def open_account(u,p,b):
    if u in users:
        print('Account exist!!')
    else:
        users.append(u)
        pins.append(p)
        balances.append(b)
def check_balance(u,p):
        if u in users:
            i=users.index(u)
            print(f"your balance is {balances[i]}")
open_account('Samia',"1234",1000)
check_balance('Samia',"1234")