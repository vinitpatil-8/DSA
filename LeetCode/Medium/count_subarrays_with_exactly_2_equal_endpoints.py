class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        total = 0
        for num in nums:
            if num in seen:
                total += 1
            else:
                seen.add(num)
        return total