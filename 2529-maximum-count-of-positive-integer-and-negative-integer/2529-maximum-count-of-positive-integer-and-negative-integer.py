class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        l=0
        r=len(nums)
        while l<r:
            mid=l+(r-l)//2
            if nums[mid]>=0:
                r=mid
            else:
                l=mid+1
        neg=l
        l=0
        r=len(nums)
        while l<r:
            mid=l+(r-l)//2
            if nums[mid]>0:
                r=mid
            else:
                l=mid+1
        pos=len(nums)-l
        return max(pos,neg)