# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        rez = []

        def sortiranje(node):
            if not node:
                return
            rez.append(node.val)
            sortiranje(node.left)
            sortiranje(node.right)
        sortiranje(root)

        return rez