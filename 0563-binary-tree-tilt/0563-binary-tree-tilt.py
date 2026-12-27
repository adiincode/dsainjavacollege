class Solution:
    def findTilt(self, root) -> int:
        self.tilt = 0
        def total(node):
            if not node:
                return 0
            left = total(node.left)
            right = total(node.right)
            self.tilt += abs(left - right)
            return node.val + left + right
        total(root)
        return self.tilt
