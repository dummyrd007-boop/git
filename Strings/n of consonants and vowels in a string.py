# 1st method
s="ed#uca1tion"
vowel="aeiouAEIOU"
vc=0
cc=0
for ch in s:
  if ch in vowel:
    vc=vc+1
  elif ch>='a' and ch<='z':
    cc=cc+1
print(vc)
print(cc)

# 2nd method
s="ed#uca1tion"
vc=0
cc=0
for ch in s:
  if(ch=='a'or ch=='e' or ch=='i' or ch=='o' or ch=='u'):
    vc=vc+1
  elif ch>='a' and ch<='z':
    cc=cc+1
print(vc)
print(cc)

# 3rd method 
s="ed#uca1tion"
vowel="aeiouAEIOU"
vc=0
cc=0
for ch in s:
  if ch.isalpha():
    if ch in vowel:
      vc=vc+1
    else:
      cc=cc+1
print(vc)
print(cc)
