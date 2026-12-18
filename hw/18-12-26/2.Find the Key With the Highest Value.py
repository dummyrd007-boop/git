marks = {"Ravi": 85, "Anu": 92, "Kiran": 78}

def highest_scorer(marks):
    maxi=0
    val=""
    for k,v in marks.items():
        if  v>maxi:
            maxi=v
            val=k
    return val
print(highest_scorer(marks))
