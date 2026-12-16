class Avg:
    def __init__(self,s1,s2,s3,s4,s5):
        self.s1=s1
        self.s2=s2
        self.s3=s3
        self.s4=s4
        self.s5=s5
        self.marks = [s1, s2, s3, s4, s5]
    def average(self):
        sums=sum(self.marks)
        a=sums/5        
        return a
s=Avg(98,99,89,85,82)
print(f"the Average of marks:{s.average()}")
'''
the Average of marks:90.6
'''



#         OR



class Avg:
    def __init__(self,s1,s2,s3,s4,s5):
        self.s1=s1
        self.s2=s2
        self.s3=s3
        self.s4=s4
        self.s5=s5
      
    def average(self):
        sums=self.s1+self.s2+self.s3+self.s4+self.s5
        a=sums/5        
        return a
s=Avg(98,99,89,85,82)
print(f"the Average of marks:{s.average()}")

#        OR



class Avg:
    def __init__(self,marks):
        self.marks=marks
              
    def average(self):
        s=0
        for ch in self.marks:
            s+=ch
        a=s/len(self.marks)
        return f"the avg is {a}"
s=Avg([98,99,89,85,82])
print(s.average())

'''
the avg is 90.6
'''
