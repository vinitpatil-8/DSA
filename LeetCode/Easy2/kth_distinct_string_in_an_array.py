class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        counts = Counter(arr)
        chars = [key for key, value in counts.items() if value == 1]
        return chars[k - 1] if len(chars) >= k else ""