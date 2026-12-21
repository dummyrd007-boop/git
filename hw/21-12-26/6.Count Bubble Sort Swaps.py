nums = [4, 3, 1, 2]
c=0
for i in range(len(nums)):
    for j in range(len(nums)-i-1):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
            c+=1

# print(nums)
print(c)
'''
5
'''
