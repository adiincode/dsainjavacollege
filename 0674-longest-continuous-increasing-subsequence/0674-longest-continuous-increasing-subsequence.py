class Solution:
    def findLengthOfLCIS(self, nums) -> int:
        best = current = 1
        for i in range(1, len(nums)):
            current = current + 1 if nums[i] > nums[i - 1] else 1
            best = max(best, current)
        return best if nums else 0
