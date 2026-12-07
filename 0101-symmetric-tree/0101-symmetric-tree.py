# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def uOgledalu(p,q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            return (p.val == q.val and uOgledalu(p.left, q.right) and 
            uOgledalu(p.right, q.left))
        
        return uOgledalu(root.left, root.right)