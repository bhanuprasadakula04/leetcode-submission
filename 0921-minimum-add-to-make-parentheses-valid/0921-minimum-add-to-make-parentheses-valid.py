class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        opn=0
        close=0
        for i in s:
            if i=="(":
                opn+=1
            else:
                if opn>0:
                    opn-=1
                else:
                    close+=1
        return opn+close