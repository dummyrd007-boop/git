password=input("enter:")
spl="!@#$%^&*"
uc=0
lc=0
d=0
s=0
if len(password)<8:
    print("Weak password")
for ch in password:
    if ch in spl:
        s+=1
    elif ch.isupper():
        uc+=1
    elif ch.islower():
        lc+=1
    
    elif ch.isdigit():
        d+=1

if uc>=1 and lc>=1 and d>=1 and s>=1:
    print("Strong Password")
else:
    print("Weak password")


'''
enter:Python@123
Strong Password
'''
