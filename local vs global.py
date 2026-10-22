num = 12

def increase_count():
    # local variable scope
    num = 13 
    print(f"LOCAL SCOPE: {num}")


increase_count()
print(f"GLOBAL SCOPE: {num}")

# using global keyword

num1 = 12

def increase_count1():
    # local variable scope changing due to global keword
    global num1
    num1 = 13
    print(f"LOCAL SCOPE: {num1}")


increase_count1()
print(f"GLOBAL SCOPE: {num1}")
