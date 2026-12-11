class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        cnt=[0]*101
        arr=[]
        for i in nums:
            cnt[i]+=1
        for v in range(1,101):
            cnt[v]+=cnt[v-1]
        for num in nums:
            if num==0:
                arr.append(0)
            else:
                arr.append(cnt[num-1])
        return arr