import random

rows = 5
columns = 5
matrix = []

for i in range(rows):
    row = []
    for j in range(columns):
        row.append(random.randrange(1, 91))
    matrix.append(row)

for i in range(rows):
    for j in range(columns):
        print(matrix[i][j], end=" ")
    print()
