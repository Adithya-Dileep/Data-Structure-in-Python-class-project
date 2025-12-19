import array as arr
a = [1,2,2,3,3,4,4,5]
a.insert(5, 6)
print(a)
print(a[2])
a.remove(2)
print(a)
count = a.count(4)
print(count)
rev = a.reverse()
print(*a)