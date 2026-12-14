class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        newSet=set(allowed)
        cnt=0
        for word in words:
            isvalid=True
            for ch in word:
                if ch not in newSet:
                    isvalid=False
                    break
            if isvalid:
                cnt+=1
        return cnt
