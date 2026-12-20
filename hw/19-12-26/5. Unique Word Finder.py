s = "red blue red green blue yellow"
words = s.split()

for word in words:
    if words.count(word) == 1:
        print(word)
        break
else:
    print("")  
'''
green
'''
