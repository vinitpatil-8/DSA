class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash_table = {}
        count = len(s)
        for char in s:
            hash_table[char] = hash_table.get(char, 0) + 1
        vals = list(hash_table.values())
        if len(vals) > k:
            vals.sort()
            for i in range(k):
                count -= vals.pop()
            return count
        else:
            return 0