'''
# Maximum and Minimum of array:
nums = [5, 3, 9, 2, 8]
n = len(nums)
maximum = minimum = nums[0]
for i in range(n):
    if nums[i] > maximum:
        maximum = nums[i]
    if nums[i] < minimum:
        minimum = nums[i]
    
print("Maximum: ", maximum)
print("Minimum: ", minimum)

# Second Largest Element:
nums = [7, 3, 9, 2, 8]
nums.sort()
print("Second Largest Element: ", nums[-2])

# Remove Duplicates from unsorted array:
nums = [3, 2, 3, 1, 2, 4]
arr = []
for i in nums:
    if i not in arr:
        arr.append(i)
print(arr)

# Positive and Negative Element Count:
nums = [3, -2, 7, -1, 0, 5, -4]
pos_cnt = 0
neg_cnt = 0

for i in nums:
    if i >=0:
        pos_cnt += 1
    if i<0:
        neg_cnt += 1
print("Positive Count: ", pos_cnt)
print("Negative Count: ", neg_cnt)

nums = [4, 3, 2, 7, 8, 2, 1, 5, 5]
dups = []
num = []
for i in nums:
    if i not in num: 
         num.append(i)
    else:
        dups.append(i)
        
print(dups)

'''