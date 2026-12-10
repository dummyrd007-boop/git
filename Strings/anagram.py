s1="silent"
s2="listen"
count=0
for ch in s1:
  if ch in s2:
    count+=1
if count==len(s2):
  print("True")
else:
  print("False")
