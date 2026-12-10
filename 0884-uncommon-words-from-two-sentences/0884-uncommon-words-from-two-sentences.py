from collections import Counter
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        arr=[]
        words1=s1.split()
        words2=s2.split()
        seen1={}
        seen2={}
        for i in words1:
            seen1[i]=seen1.get(i,0)+1
        for j in words2:
            seen2[j]=seen2.get(j,0)+1
        combine=dict(Counter(seen1)+Counter(seen2))
        for val in combine:
            if combine[val]==1:
                arr.append(val)
        return arr
        