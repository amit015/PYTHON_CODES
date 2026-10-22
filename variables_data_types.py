
# variable naming conventions
# variable names must start with either letter or underscore
# variable names must not contain any python keywords
# variable names are case sensitive
# variable names contain only letters, digits and underscore
# variable names cannot start with letter

name = "Anirudh"
age = 25
Age = 26.8
AGE = 28
gender = "Male"
is_student = True

print(name)
print(age)
print(gender)

print(name, age, gender)
print(Age, age, AGE)

# Data Types

print(type(age))
print(type(Age))
print(type(gender))
print(type(is_student))

# Print Statements

print("Hello My name is",name,"and Age is",age,"and gender is",gender)
print(name, end=" ")
print(age)
print(gender)
print(f"Hello my name is {name} and my age is {age+1} and gender is {gender}")





