cart = {"pen": 100, "bag": 800, "book": 300}
total=0
for v in cart.values():
    total+=v
if total>=1000:
    d=total*(10/100)
    total-=d
print(f"{total:.2f}")

'''
1080.00
'''
