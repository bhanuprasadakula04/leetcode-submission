class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        return [self.findfirst(nums, target), self.findlast(nums, target)]

    def findfirst(self, nums, target):
        l = 0
        r = len(nums) - 1
        ans = -1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                ans = mid
                r = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return ans

    def findlast(self, nums, target):
        l = 0
        r = len(nums) - 1
        ans = -1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                ans = mid
                l = mid + 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return ans
