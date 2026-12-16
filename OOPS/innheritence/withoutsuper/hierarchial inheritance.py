class ANR:
    def __int__(self,studios,bankbalance):
        self.studios=studios
\
    def properties(self):
        print(f"ANR is having studios and 10000000 bank balance")
        
class Nagarjuna(ANR): #multilevel inheritance
    def __init__(self):
        pass
    def nagprop(self):
        print("nagarjuna is having annapurna studios")
class Nagachaitanya(Nagarjuna): #single inheritance
    def __init__(self):
        pass
class Akhil(Nagarjuna): #single inheritance
    def __init__(self):
        pass
        

n=Nagachaitanya()
n.properties()
n.nagprop()

print()

a=Akhil()
n.properties()
n.nagprop()

'''
ANR is having studios and 10000000 bank balance
nagarjuna is having annapurna studios

ANR is having studios and 10000000 bank balance
nagarjuna is having annapurna studios
''
