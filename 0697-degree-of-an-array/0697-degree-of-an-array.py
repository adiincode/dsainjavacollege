from collections import Counter

class Solution:
    def findShortestSubArray(self, nums) -> int:
        count = Counter(nums)
        degree = max(count.values())
        first, last = {}, {}
        for i, x in enumerate(nums):
            first.setdefault(x, i)
            last[x] = i
        return min(last[x] - first[x] + 1 for x in count if count[x] == degree)
