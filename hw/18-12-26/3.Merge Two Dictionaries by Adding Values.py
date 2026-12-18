dict1 = {"apple": 4}
dict2 = {"orange": 6}
def merge_inventory(dict1, dict2):
    for k,v in dict2.items():
        if k in dict1 and k in dict2:
            dict1[k]+=dict2[k]
        else:
            dict1[k]=dict2[k]
    return dict1
print(merge_inventory(dict1, dict2))
    
