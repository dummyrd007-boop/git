nums = [4, 5, 1, 2, 1, 4, 5]
def first_non_repeating(nums):
    res={}
    for ch in nums:
        if ch not in res:
            res[ch]=1
        else:
            res[ch]+=1
    
    for k,v in res.items():
        if res[k]==1:
            return k
        
    return -1

print(first_non_repeating(nums))
