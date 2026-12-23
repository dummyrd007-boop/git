def count_expensive(cart, budget):
    count = 0
    for item in cart:
        if type(item) == list:
            count += count_expensive(item, budget)
        elif item > budget:
            count += 1
    return count

cart = [50, [120, 80], [200, [150]], 90]
budget = 100
print(count_expensive(cart, budget))
