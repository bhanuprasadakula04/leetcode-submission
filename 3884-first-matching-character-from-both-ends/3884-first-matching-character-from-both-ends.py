class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        r=len(s)-1
        for l in range(len(s)):
            if s[l]==s[r]:
                return l
            else:
                r-=1
        return -1