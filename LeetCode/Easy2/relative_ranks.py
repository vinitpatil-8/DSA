class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        original = score.copy()
        score.sort()
        hash_map = {}
        n = len(score)
        for i in range(n):
            if n - i > 3:
                hash_map[score[i]] = str(n - i)
            elif n - i == 3:
                hash_map[score[i]] = "Bronze Medal"
            elif n - i == 2:
                hash_map[score[i]] = "Silver Medal"
            else:
                hash_map[score[i]] = "Gold Medal"
        for i in range(n):
            original[i] = hash_map[original[i]]
        return original