# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        vals = []
        node = head
        while node:
            vals.append(node.val)
            node = node.next
        res = [0] * len(vals)
        stack = []
        for i, x in enumerate(vals):
            while stack and vals[stack[-1]] < x:
                res[stack.pop()] = x
            stack.append(i)
        return res
