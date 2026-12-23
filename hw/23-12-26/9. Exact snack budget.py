def exactbudget(prices, budget):
    if budget == 0:
        return True
    if budget < 0 or len(prices) == 0:
        return False
    include = exactbudget(prices[1:], budget - prices[0])
    exclude = exactbudget(prices[1:], budget)
    return include or exclude

prices = [4, 7, 9, 12]
budget = 16
print(exactbudget(prices, budget))
