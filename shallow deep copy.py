import copy

x = [1, 2, 3] #mutable list
y = [5,4,6]

print(id(x),x)
print(id(y),y)

x = y # only references are copied 

print(id(x),x)
print(id(y),y)

x = 9 # immutable int type
y = 10

print(id(x),x)
print(id(y),y)

x = y # only references are copied  

print(id(x),x)
print(id(y),y)

y = 188

print(id(x),x)
print(id(y),y)


x = "AMIT"
y = "AMIT 12"

print(id(x),x)
print(id(y),y)

x = y # only references are copied  

print(id(x),x)
print(id(y),y)


# SHALLOW COPY

x = [[1,2],2,3,4]
y = [[5,6],7,8]

x = y.copy()  #it gives shallow copy and no referneces are changed

print(id(x),x)
print(id(y),y)

y[0].append(1)
y.append(111)

print(id(x),x)
print(id(y),y)

# DEEP COPY

x = [[1,2],2,3,4]
y = [[5,6],7,8]

x = copy.deepcopy(y) #it gives deep copy and no referneces are changed and nested are also copied by value

print(id(x),x)
print(id(y),y)

y[0].append(1)
y.append(111)

print(id(x),x)
print(id(y),y)

print(x is y) #check by memory address
print(x == y) #check by values