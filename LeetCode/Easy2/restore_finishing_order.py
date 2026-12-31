class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        hashed = set(friends)
        final = []
        i = 0
        while len(final) < len(friends):
            if order[i] in hashed:
                final.append(order[i])
            i += 1
        return final