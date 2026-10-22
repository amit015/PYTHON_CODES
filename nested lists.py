# 3*3
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(matrix)
print(type(matrix))

print(matrix[0])
print(matrix[0][2])
print(matrix[2][2])

rows = len(matrix)
columns = len(matrix[0])

for row in range(0,rows):
    for col in range(0,columns):
        print(matrix[row][col], end=" ")
    print()

