class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        i = 0
        j = 0
        for direction in commands:
            if direction == "RIGHT":
                j += 1
            elif direction == "LEFT":
                j -= 1
            elif direction == "DOWN":
                i += 1
            else:
                i -= 1
        return (i*n) + j