'''
# Linear search:
def linear_search(arr, target):
    for idx in range(len(arr)):
        if arr[idx] == target:
            return idx
    return -1

arr_1 = [21, 35, 48, 11, 27]
target = 27
print(f"Found at Index: {linear_search(arr_1, target)}")

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
            
arr_2 = [11, 21, 27, 32, 48]
target = 27
print(f"Found at Index: {binary_search(arr_2, target)}")
    
# input: 6 30 50
# input 29 38 12 48 39 55
# output 38 48 39

x, y, z = map(int, input().split())
ls = []
for i in range(x):
    a = int(input())
    ls.append(a)
    
for j in ls:
    if j>=y and j<=z:
        print(j, end="")
 
 
# input: 7 9 -3 8 -6 -7 8 10
# output: 19  

ls = [7, 9, -3, 8, -6, -7, 8, 10]
prods = 0
ams = 0
for i in ls:
    for j in ls:
        if i != j:
            prod = i * j
            if prod > prods:
                prods= prod
                ans = i + j
print(prods, ans)


'''   