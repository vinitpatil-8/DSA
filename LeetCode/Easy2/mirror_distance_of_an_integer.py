class Solution:
    def mirrorDistance(self, n: int) -> int:
        numstring = str(n)
        return abs(n - int(numstring[::-1]))