# reverse a string without slicing or built-in functions

st="Hello"
for i in range(-1,-(len(st)+1),-1):
  print(st[i],end="")

# 2nd method
s="hello"
result=""
for i in range(len(s)-1,-1,-1):
  result+=s[i]
print(result)

# 3rd method
s="hello"
result=""
for ch in s:
  result=ch+result
print(result)
