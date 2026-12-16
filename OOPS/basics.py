class Student:
 clg="smec" #class attribute
 def __init__(self,name):
     self.name=name

 def details(self,roll):
        self.roll=roll
        print(f"the student roll no is:{roll}")

 def branch(self,branch):
    self.branch=branch
    print(f"the student branch n is:{branch}")   
     
o=Student("tara")
print(o.name)
print(o.clg)
o.details(88)
o.branch("cse")

'''
tara
smec
the student roll no is:88
the student branch n is:cse
'''
