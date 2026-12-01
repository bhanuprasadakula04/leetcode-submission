class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bs(findfirst):
            l=0
            r=len(nums)-1
            ans=-1
            while l<=r:
                mid=(l+r)//2
                if nums[mid]==target:
                    ans=mid
                    if findfirst:
                        r=mid-1
                    else:
                        l=mid+1
                elif nums[mid]<target:
                    l=mid+1
                else:
                    r=mid-1
            return ans
        f=bs(True)
        d=bs(False)
        return [f,d]
            
        