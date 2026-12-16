# Self written solution

# import copy
# class Solution:
#     def rotate(self, matrix: list[list[int]]) -> None:
#         rotated = []
#         n = len(matrix)
#         current = 0
#         for i in range(n):
#             temp = []
#             for j in range(n):
#                 temp.append(matrix[n-j-1][current])
#             rotated.append(temp)
#             current += 1
#         matrix[:] = copy.deepcopy(rotated)