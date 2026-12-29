class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        k = n//m
        num2 = (k*(k+1)*m)//2
        return (n * (n+1))//2 - 2*num2