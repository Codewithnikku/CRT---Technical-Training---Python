ls = [5,7, 8, 3,7, 8, 9, 2, 3]
res = []
count = 0
for num in ls:
    if num not in res:
        res.append(num)
    else:
        count += 1
print("Repeated Count: ", count)