'''
s = "gasgg54@#vscsd!s*"
sc = []
count = 0

for i in s:
    if i.isalpha():
        sc.append(i)
        count+=1
    else:
        break
print(count)

'''