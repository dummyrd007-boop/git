sentence = "Python is easy, and Python is powerful."

def most_frequent_word(sentence):
   
    words=sentence.split()
    res={}
    for word in words:
        word = word.strip(".,!?").lower() #important
        if word not in res:
            res[word]=1
        else:
            res[word]+=1
    maxi=0
    key=""
    for k,v in res.items():
        if res[k]>maxi:
            maxi=res[k]
            key=k
        elif res[k]==maxi:
            maxi=res[k]
            new=k
            key=min(k,key)
    return key

print(most_frequent_word(sentence))
