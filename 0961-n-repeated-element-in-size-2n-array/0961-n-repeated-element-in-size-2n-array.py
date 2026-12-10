class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        seen=set()
        for val in nums:
            if val in seen:
                return val
            seen.add(val)