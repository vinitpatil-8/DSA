class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = []
        ans = 1
        rowIndex+=1
        for i in range(1, rowIndex+1):
            row.append(ans)
            ans = ans * (rowIndex-i)
            ans = int(ans/i)
        return row