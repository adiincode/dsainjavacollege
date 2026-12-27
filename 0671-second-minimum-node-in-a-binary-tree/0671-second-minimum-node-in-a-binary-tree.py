class Solution:
    def findSecondMinimumValue(self, root) -> int:
        values = set()
        def dfs(node):
            if node:
                values.add(node.val)
                dfs(node.left)
                dfs(node.right)
        dfs(root)
        ordered = sorted(values)
        return ordered[1] if len(ordered) > 1 else -1
