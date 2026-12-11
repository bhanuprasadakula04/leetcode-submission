class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        seen1={}
        seen2={}
        cnt=0
        for i in words1:
            seen1[i]=seen1.get(i,0)+1
        for j in words2:
            seen2[j]=seen2.get(j,0)+1
        for val in seen1:
            if seen1[val]==1 and seen2.get(val ,0 )==1:
                cnt+=1
        return cnt