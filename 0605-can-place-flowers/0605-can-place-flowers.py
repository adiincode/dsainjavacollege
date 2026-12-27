class Solution:
    def canPlaceFlowers(self, flowerbed, n: int) -> bool:
        bed = [0] + flowerbed + [0]
        for i in range(1, len(bed) - 1):
            if bed[i - 1] == bed[i] == bed[i + 1] == 0:
                bed[i] = 1
                n -= 1
                if n <= 0:
                    return True
        return n <= 0
