# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

# class Solution:
#     def firstBadVersion(self, n: int) -> int:
#         start = 1
#         end = n
#         while start <= end:
#             if isBadVersion((start+end)//2):
#                 end = (start+end)//2 - 1
#             else:
#                 start = (start+end)//2 + 1
#         return start