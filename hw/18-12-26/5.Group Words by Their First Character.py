words = ["apple", "ant", "bat", "ball", "cat"]
def group_by_first_character(words):
    res={}
    for word in words:
        ch=word[0]
        if ch not in res:
            res[ch]=[word]
        else:
            res[ch]+=[word]
    return res

print(group_by_first_character(words))
