sentence = "Python is fun, and Python is powerful."

def count_unique_words(sentence):
    s=""
    for ch in sentence:
        if ch.isalpha() or ch==' ':
            s+=ch
    words=s.lower().split()
    m=set(words)
    return len(m)
print(count_unique_words(sentence))
