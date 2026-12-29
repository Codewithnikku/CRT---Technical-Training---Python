arr = [1, 2, 3, 4, 5]
n = len(arr)
k = 2

ans = []
for i in range(n - k, n):
    ans.append(arr[i])

for i in range(0, n - k):
    ans.append(arr[i])

print(ans)