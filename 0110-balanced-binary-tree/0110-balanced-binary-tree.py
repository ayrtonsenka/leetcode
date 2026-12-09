# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def visina(node):
            if not node:
                return 0
            leva = visina(node.left)
            if leva == -1:
                return -1
            desna = visina(node.right)
            if desna == -1:
                return -1
            if abs(leva - desna) > 1:
                return -1
            
            return 1+max(leva, desna)

        return visina(root) != -1