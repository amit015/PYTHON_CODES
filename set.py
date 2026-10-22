list1 = [1,1,1,1,2,2,3,3,3,6,4,4,7,7]
common_set = set(list1)

print(list1)
print(common_set)

allowed_users = {'priya', 'anmol', 'jack'}

user_name = input("ENter username:")
if user_name in allowed_users:
    print("ACCESS")
else:
    print("NOT ACCESS")

#ADD

allowed_users.add("anmol1")
print(allowed_users)

allowed_users.update({"anmol88"})
print(allowed_users)

allowed_users.discard("anmol88")
print(allowed_users)

allowed_users.pop()
print(allowed_users)

allowed_users.remove("anmol1")
print(allowed_users)

allowed_users.clear()
print(allowed_users)