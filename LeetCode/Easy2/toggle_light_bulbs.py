class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashbulb = {}
        for bulb in bulbs:
            if bulb in hashbulb:
                hashbulb.pop(bulb)
            else:
                hashbulb[bulb] = 1
        on_bulbs = list(hashbulb.keys())
        on_bulbs.sort()
        return on_bulbs