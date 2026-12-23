balance = 100
transactions = [-40, 20, -90, 50]

def wallet(transactions, balance):
    if len(transactions) == 0:
        return balance
    newbalance = balance + transactions[0]
    return min(balance, wallet(transactions[1:], newbalance))

print(wallet(transactions, balance))
