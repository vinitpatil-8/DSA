# class Solution:
#     def generate(self, numRows: int) -> list[list[int]]:
#         def getNum(r, c):
#             result = 1
#             for i in range(1, c):
#                 result = result * (r-i)
#                 result = result / i
#             return result
#         triangle = []
#         for i in range(1, numRows+1):
#             temp = []
#             for j in range(1, i+1):
#                 temp.append(int(getNum(i, j)))
#             triangle.append(temp)
#         return triangle

# Optimal Solution - 

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle = []
        def getRow(row):
            Currentrow = []
            ans = 1
            for i in range(1, row+1):
                Currentrow.append(ans)
                ans = ans * (row-i)
                ans = int(ans/i)
            return Currentrow
        for i in range(1, numRows+1):
            triangle.append(getRow(i))
        return triangle