class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        charS  = list(s)
        charT  = list(t)

        charS.sort()
        charT.sort()

        return charS == charT