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

# Sum the adjacent element 
nums = [10, 11, 7, 12, 14]
for i in range(len(nums) - 1):
    if nums[i+1] in nums:
        sum += abs(nums[i]-nums[i+1])
print(sum)

# Indexing
arr = [1, 2, 3, 5, 5, 5, 1, 2, 4, 4, 6, 6, 6]
print(arr.index(1))
print(arr.index(2))
print(arr.index(3))
print(arr.index(4))
print(arr.index(5))
print(arr.index(6))

# list comrehension:
s = [i*i for i in range(1, 11)]
print(s)

power = [2**i for i in range(1, 6)]
print(power)

s = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [i for i in s if i%2==0]
print(evens)

squares_int = {x:x*x for x in range(1, 6)}
print(squares_int)
squares_dbl = {x:2*x for x in range(1, 6)}
print(squares_dbl)

a, b = [int(x) for x in input("Enter numbers: ").split()]
print("Product: ", a*b)

a, b = map(float, input().split())
print("Product: ", a*b)

string = "ababababbabababa"
print(string.replace('a', 'b'))
print(string.replace('b', 'a'))

'''

# import datetime

# date_time = datetime.datetime.now()
# print("Date Time: ",{:%d/%m/%y %H:%M:%S}.format(date))

