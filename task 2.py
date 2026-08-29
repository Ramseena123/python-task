l1=[1,2,3,4,5,6,7,8,9,10]
print(l1)
l1.insert(10,11)
print(l1)
l1.extend([12,13,14,15])
print(l1)
l1[2:2] = [2.5]
print(l1)
l1.remove(15)
print(l1)
t1=tuple(l1)
print(t1)