# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        resenje = []
        stek = []
        node = root

        while node or stek:
            while node:
                stek.append(node)
                node = node.left
            node = stek.pop()
            resenje.append(node.val)
            node = node.right
        
        return resenje

