# Self written solution

# class Solution:
#     def setZeroes(self, matrix: list[list[int]]) -> None:
#         row = set()
#         col = set()
#         for i in range(len(matrix)):
#             for j in range(len(matrix[0])):
#                 if matrix[i][j] == 0:
#                     row.add(i)
#                     col.add(j)
#         for i in range(len(matrix)):
#             for j in range(len(matrix[0])):
#                 if i in row or j in col:
#                     matrix[i][j] = 0

# Optimal 

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        col0 = 1

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    if j!=0:
                        matrix[0][j] = 0
                    else:
                        col0 = 0
        
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] != 0:
                    if matrix[0][j] == 0 or matrix[i][0] == 0:
                        matrix[i][j] = 0
        
        if matrix[0][0] == 0:
            for i in range(len(matrix[0])):
                matrix[0][i] = 0
        
        if col0 == 0:
            for i in range(len(matrix)):
                matrix[i][0] = 0
