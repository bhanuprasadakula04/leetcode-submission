class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        r=len(letters)-1
        l=0
        while l<r:
            mid=(l+r)//2
            if letters[mid]>target:
                r=mid
            elif letters[mid]<=target:
                l=mid+1
        return  letters[l] if letters[l]>target else letters[0]