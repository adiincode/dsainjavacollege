from collections import deque

class Solution:
    def averageOfLevels(self, root):
        res = []
        queue = deque([root])
        while queue:
            level = [queue.popleft() for _ in range(len(queue))]
            res.append(sum(node.val for node in level) / len(level))
            for node in level:
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return res
