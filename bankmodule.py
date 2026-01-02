bal=1000
def deposit(amount):
    global bal
    if amount<=0:
        return "amount should be greater than zero"
    else:
        bal=bal+amount 
        return f"bal is {bal}"
def withdrawl(amount):
    global bal
    if amount>bal:
        return "insufficient funds cannot withdrawl"
    else:
        bal=bal-amount                
    return f"bal is {bal}"
 