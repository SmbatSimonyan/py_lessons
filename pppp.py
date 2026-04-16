# import numpy as np

# n = int(input("enter the size: "))
# matrix = np.random.randint(0, 14, (n, n))
# print(matrix)

# result = []

# for col in range(n):
#     column_values = []
#     for row in range(n):
#         if matrix[row][col] % 7 == 0:
#             column_values.append(int(matrix[row][col]))
#     result.append(column_values)

# print(result)
# import numpy as np

# n = int(input("enter the size: "))
# matrix = np.random.randint(0, 14, (n, n))
# print(matrix)

# result = []
# for i in range(n):
#     result.append(min(matrix[i]))
# print(max(result))

# from random import *
# def stacum(matrix,n):
#     k = 0
#     for j in range(n):
#         if matrix[j][j]>0:
#             k+=1
#     return k

# n = int(input("enter the size: "))
# matrix = [[randint(-50,50) for i in range(n)] for i in range(n)]
# print(matrix)
# p = stacum(matrix,n)
# print(p)
