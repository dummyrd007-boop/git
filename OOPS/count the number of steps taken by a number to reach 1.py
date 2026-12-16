class Steps:
    def __init__(self,num):
        self.num=num
    def countstep(self):
        n=self.num
        c=0
        while n>0:
            if n%2==0:
                n=n//2
                c+=1
            else:
                n=n-1
                c+=1
        return f"number of steps:{c}"
number=int(input("enter num: "))
s=Steps(number)
print(s.countstep())

'''
enter num: 17
number of steps:6
'''
