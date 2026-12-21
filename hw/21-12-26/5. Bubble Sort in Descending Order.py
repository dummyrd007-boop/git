nums = [5, 1, 8, 3, 8]
for i in range(len(nums)):
    for j in range(len(nums)-i-1):
        if nums[j]<nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]

print(nums)
'''
[8, 8, 5, 3, 1]
'''
