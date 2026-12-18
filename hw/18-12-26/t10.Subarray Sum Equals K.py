nums = [1, 2, 3]
k = 3
def subarray_sum(nums, k):
    i=0
    j=1
    c=0
    sum=nums[0]
    while i<len(nums) :
        if sum==k:
            c+=1
            sum -= nums[i]
            i+=1
        elif sum<k:
            if j == len(nums):    
                break
            sum+=nums[j]
            j+=1
        else:
            while sum>k:
                
                sum-=nums[i]
                i+=1
    return c
print(subarray_sum(nums, k))
