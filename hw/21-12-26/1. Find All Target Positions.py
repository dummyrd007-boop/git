nums = [4, 7, 4, 2, 4]
target = 4
i=[]
for e in range(len(nums)):
    if nums[e]==target:
        i.append(e)
print(i)

'''
[0, 2, 4]
'''
