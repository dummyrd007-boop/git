# using built-in
arr=[10,19,88,99,9,100]
arr.sort(reverse=True)
print(arr[1])

# without

arr=[10,19,88,80,9,100,99]
max=0
sec=0
for i in range(len(arr)):
  if arr[i]>max:
    sec=max
    max=arr[i]

  elif arr[i] > sec and arr[i] != max: # checks elements after max element without this ouput would be 88 because it is before 100
    sec = arr[i]
print(sec)
