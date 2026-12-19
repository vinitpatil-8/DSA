class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        while len(s) > 0 and i < len(words):
            if s.startswith(words[i]):
                s = s[len(words[i]):]
                i += 1
            else:
                return False
        return len(s) == 0