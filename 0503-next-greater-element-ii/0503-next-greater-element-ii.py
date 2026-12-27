class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)
        arr=[-1]*n
        for i in range(2*(n-1),-1,-1):
            curr=nums[i%n]
            while stack and stack[-1]<=curr:
                stack.pop()
            if i<n and stack:
                arr[i]=stack[-1]
            stack.append(curr)
        return arr