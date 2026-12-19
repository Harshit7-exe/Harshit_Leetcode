class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        n = len(s)
        for word in words:
            if idx + len(word) > n:
                return False
            for ch in word:
                if s[idx] != ch:
                    return False
                idx += 1
            if idx == n:
                return True
        return False



        