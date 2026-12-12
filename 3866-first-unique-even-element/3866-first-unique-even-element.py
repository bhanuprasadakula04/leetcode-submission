class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        seen={}
        for i in nums:
            seen[i]=seen.get(i,0)+1
        for key ,val in seen.items():
            if key%2==0 and val==1:
                return key
        return -1