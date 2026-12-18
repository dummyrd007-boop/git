nums = [1, 2, 2, 3, 1, 1]
res={}
def count_frequency(nums):
    for i in nums:
        if i not in res:
            res[i]=1
        else:
            res[i]+=1
    return res
print(count_frequency(nums))
