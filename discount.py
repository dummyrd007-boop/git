bill=float(input("enter bill :"))
if bill>1000:
  discount=(10/100)*(bill)
elif bill>500:
  discount=(5/100)*(bill)
else:
  discount=0
final=bill-discount
print(f"The final  amount is {final}")
