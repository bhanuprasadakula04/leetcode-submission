class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        def findmax(piles):
            maxi=float('-inf')
            for i in range(len(piles)):
                maxi=max(maxi,piles[i])
            return maxi
        def calculateH(piles,hourly):
            totalH=0
            for i in range(len(piles)):
                totalH+=(piles[i]+hourly -1 )// hourly 
            return totalH
        l,r=1,findmax(piles)
        while l<=r:
            mid=(l+r)//2
            totalH=calculateH(piles,mid)
            if totalH<=h:
                r=mid-1
            else:
                l=mid+1
        return l