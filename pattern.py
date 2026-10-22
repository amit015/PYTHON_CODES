"""
    5
   45
  345
 2345
12345 
"""

for i in range(1, 6):
    for j in range(1,7 - i):
        print(" ", end=" ")

    for k in range(j, 6):
        print(k, end=" ")
    print()