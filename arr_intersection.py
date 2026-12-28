l1 = [1, 2, 2, 1]
l2 = [2, 2]
ans = []

l1_set = set(l1)
l2_set = set(l2)
print(f"Output: {l1_set.intersection(l2_set)}")

for i  in l2:
    if i in l2 and i not in ans:
        ans.append(i)
        
print(f"Output: {ans}")