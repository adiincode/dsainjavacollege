class Solution:
    def distributeCandies(self, candyType) -> int:
        return min(len(set(candyType)), len(candyType) // 2)
