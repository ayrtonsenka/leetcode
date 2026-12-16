# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        c = Counter()

        def f(node):
            if not node:
                return 
            c[node.val] += 1
            f(node.left)
            f(node.right)
        f(root)

        maks = max(c.values())

        return [i for i,v in c.items() if v == maks]

