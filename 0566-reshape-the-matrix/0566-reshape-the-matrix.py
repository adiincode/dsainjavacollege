class Solution:
    def matrixReshape(self, mat, r: int, c: int):
        rows, cols = len(mat), len(mat[0])
        if rows * cols != r * c:
            return mat
        flat = [x for row in mat for x in row]
        return [flat[i * c:(i + 1) * c] for i in range(r)]
