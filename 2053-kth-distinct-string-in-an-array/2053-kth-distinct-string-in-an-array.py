class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = 0
        freq = {}
        for s in arr:
            freq[s] = freq.get(s, 0) + 1
        for s in arr:
            if freq[s] ==1:
                count += 1
                if count == k:
                    return s
        return ""