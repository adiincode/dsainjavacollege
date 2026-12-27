from collections import Counter

class Solution:
    def findLHS(self, nums) -> int:
        count = Counter(nums)
        return max((count[x] + count[x + 1] for x in count if x + 1 in count), default=0)
