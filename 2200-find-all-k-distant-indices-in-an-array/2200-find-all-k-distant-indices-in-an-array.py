class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        res = []
        last = -1
        for j, x in enumerate(nums):
            if x == key:
                start = max(last + 1, j - k)
                end = min(len(nums) - 1, j + k)
                res.extend(range(start, end + 1))
                last = end
        return res
