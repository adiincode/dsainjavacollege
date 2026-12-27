class Solution:
    def imageSmoother(self, img):
        rows, cols = len(img), len(img[0])
        res = [[0] * cols for _ in range(rows)]
        for i in range(rows):
            for j in range(cols):
                total = count = 0
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        x, y = i + di, j + dj
                        if 0 <= x < rows and 0 <= y < cols:
                            total += img[x][y]
                            count += 1
                res[i][j] = total // count
        return res
