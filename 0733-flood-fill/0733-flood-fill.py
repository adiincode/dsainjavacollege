class Solution:
    def floodFill(self, image, sr: int, sc: int, color: int):
        start = image[sr][sc]
        if start == color:
            return image
        rows, cols = len(image), len(image[0])
        stack = [(sr, sc)]
        while stack:
            x, y = stack.pop()
            if 0 <= x < rows and 0 <= y < cols and image[x][y] == start:
                image[x][y] = color
                stack.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
        return image
