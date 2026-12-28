'''
# p1
# a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# a[::2] = 10, 20, 30, 40, 50, 60
# print(a) ----------> ValueError: attempt to assign sequence of size 6 to extended slice of size 

# p2
a = [1, 2, 3, 4, 5]
print(a[3:0:-1]) ----------> [4, 3, 2]

# p3
def func(val, values):
    var = 1
    values[0] = 44
    
t = 3
v = [1, 2, 3]
func(t, v)
print(t, v[0]) ----------> 3 44

# p4
arr = [[1, 2, 3, 4],
       [4, 5, 6, 7],
       [8, 9, 10, 11],
       [12, 13, 14, 15]]
for i in range(0, 4):
    print(arr[i].pop(), end=" ") ----------> 4 7 11 15

# p5
def func(i, values=[]):
    values.append(i)
    print(values, end=" ")
    
func(1)
func(2)
func(3) ----------> [1] [1, 2] [1, 2, 3] 

# p6
arr = [1, 2, 3, 4, 5, 6]
for i in range(1, 6):
    arr[i-1] = arr[i]
    
for i in range(0, 6):
    print(arr[i], end=" ") ----------> 2 3 4 5 6 6
    
# p7
f1 = ["Apple", "Cherry", "berry", "Papaya"]
f2 = f1
f3 = f1[:]

f2[0] = "Guava"
f3[1] = "Kiwi"

sum = 0
for i in (f1, f2, f3):
    if i[0] == "Guava":
        sum += 1
    if i[1] == "Kiwi":
        sum += 20
print(sum) ----------> 22


# p8
dict = {(1, 2):1, (2, 3): 2, (4, 5): 3}
print(dict[4,5]) ----------> 3

# p9
a = {'a': 1, 'b': 2, 'c': 3}
print(a['a', 'b'])  ----------> KeyError: ('a', 'b')

# p10
fruit = {}
def addone(i):
    if i in fruit:
        fruit[i] += 1
    else:
        fruit[i] = 1
        
addone('Apple')
addone('Banana')
addone('apple')

print(len(fruit)) ----------> 3

# p11
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1] += 1

sum = 0
for i in arr:
    sum += arr[i]
    
print(f"Sum: {sum}")

# p12
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1.0] = 4

sum = 0
for i in arr:
    sum += arr[i]
    
print(f"Sum: {sum}")

# p13
dict = {}
dict[(1, 2, 4)] = 8
dict[(4, 2, 1)] = 10
dict[(1, 2)] = 12

sum = 0
for k in dict:
    sum += dict[k]
print(sum) ----------> 30
print(dict) ----------> {(1, 2, 4): 8, (4, 2, 1): 10, (1, 2): 12} 

# p14
dict = {'c': 97, 'a': 96, 'b': 98}
for _ in sorted(dict):
    print(dict[_], end=" ")
    
# p15
val = 21
name = "Anuj"
status = True
Pi = 3.14

print(id(val))
print(id(name))
print(id(status))
print(id(Pi))

print(type(val))
print(type(name))
print(type(status))
print(type(Pi))

'''
