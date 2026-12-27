class Solution:
    def arrayPairSum(self, nums) -> int:
        nums.sort()
        return sum(nums[::2])
