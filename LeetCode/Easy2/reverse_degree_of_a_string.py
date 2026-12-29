class Solution:
    def reverseDegree(self, s: str) -> int:
        total = 0
        for index, item in enumerate(s):
            total += (index+1) * (123 - ord(item))
        return total