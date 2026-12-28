nums = [1, 1, 0, 1, 1, 1]

max_occ = 0
count = 0

for i in range(len(nums)):
    if nums[i] == 1:
        count += 1
        max_occ = max(max_occ, count)
    else:
        count = 0

print(max_occ)