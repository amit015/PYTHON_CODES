dict1 = {}

print(dict1, type(dict1))

dict1 = {"eng": 66, "hin": 78, "maths": 99}

print(dict1, type(dict1))

dict1["hist"] = 90

dict1["eng"] = 56

print(dict1, type(dict1))

marks = dict1.get("eng")

print(marks)

marks = dict1.get("sci")

print(marks)

marks = dict1.get("sci", -1)

print(marks)

dict1.update({"sci": 90, "comp": 78})

print(dict1, type(dict1))

dict1.pop("sci")

print(dict1, type(dict1))

del dict1["hin"]

print(dict1, type(dict1))

dict1.clear()

print(dict1, type(dict1))

dict1.update({'eng': 56, 'hin': 78, 'maths': 99, 'hist': 90, 'comp': 78})

print(dict1, type(dict1))

dict3 = {"english": 66, "hindi": 78, "mathematics": 99}

for k in dict3.keys():
    print(k)

for v in dict3.values():
    print(v)

for details in dict3.items():
    print(details)

dict4 = {
    "ankit" : {"english": 66, "hindi": 78, "mathematics": 99},
    "priya": {"english": 68, "hindi": 79, "mathematics": 9},
    "bhanu": {"english": 69, "hindi": 38, "mathematics": 19},
    "rahul": {"english": 76, "hindi": 28, "mathematics": 90}
}

ans = dict(sorted(dict4.items(), key=lambda x:sum(x[1].values())))
print(ans)
# descending
ans2 = dict(sorted(dict4.items(), key=lambda x:sum(x[1].values()),reverse=True))
print(ans2)

dict5 = {
    "ankit" : [66, 67, 9],
    "priya": [26, 6, 99],
    "bhanu": [6, 34, 90],
    "rahul": [6, 7, 96],
}

ans6 = dict(sorted(dict5.items(), key=lambda x:x[1][-1]))
print(ans6)
# descending
ans3 = dict(sorted(dict5.items(), key=lambda x:x[1][-1],reverse=True))
print(ans3)