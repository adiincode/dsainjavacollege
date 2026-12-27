class Solution:
    def diameterOfBinaryTree(self, root) -> int:
        self.best = 0
        def depth(node):
            if not node:
                return 0
            left = depth(node.left)
            right = depth(node.right)
            self.best = max(self.best, left + right)
            return 1 + max(left, right)
        depth(root)
        return self.best
