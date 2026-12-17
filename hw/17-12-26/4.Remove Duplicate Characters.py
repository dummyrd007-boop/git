s = "programming"
res=[]
def remove_duplicate_chars(s):
    for ch in s:
        if ch not in res:
            res.append(ch)
    return "".join(res)
print(remove_duplicate_chars(s))


