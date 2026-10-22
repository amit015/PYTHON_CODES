list1 = [10, 20, 30, 40, 50,110, 60, 70, 80, 90]

list1.append(1000)
print(list1)

list1.insert(1,42)
print(list1)

list1.remove(1000)
print(list1)

list1.pop()
print(list1)

list1.sort()
print(list1)

list1.sort(reverse=True)
print(list1)

list1.reverse()
print(list1)

list3ShallowCopy = list1.copy()

print(id(list1))
print(id(list3ShallowCopy))

list3ShallowCopy.append(1)
list3ShallowCopy.append(1)
list3ShallowCopy.append(1)
list3ShallowCopy.append(1)
list3ShallowCopy.append(1)

print(list3ShallowCopy.count(1))
print(list1)
print(list3ShallowCopy)

list3ShallowCopy.remove(1)

print(list3ShallowCopy)
print(list3ShallowCopy.index(110)) # index of 110 element






