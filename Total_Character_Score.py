from collections import Counter
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:

        occr_dict = Counter(word)
        
        res = 0
        for idx, ch in enumerate(chars):
            
            occr = limits[idx]
            if(occr_dict[ch] >= occr):
                res += occr
            else:
                res += occr_dict[ch]

        return res