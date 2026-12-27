from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        charS = Counter(s)
        charT = Counter(t)

        return charS == charT
        
        