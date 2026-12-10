class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        seen={}
        seen1=set()
        for i in arr:
            seen[i]=seen.get(i,0)+1
        for key,val in seen.items():
            if val  in seen1:
                return False
            seen1.add(val)
        return True