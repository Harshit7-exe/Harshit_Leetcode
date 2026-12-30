class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        count = 0
        freq1 = {}
        freq2 = {}
        for s in words1:
            freq1[s] = freq1.get(s, 0) + 1
        for s in words2:
            freq2[s] = freq2.get(s, 0) + 1
        for s in freq1:
            if freq1[s] == 1 and freq2.get(s, 0) == 1:
                count += 1
        return count

        
        