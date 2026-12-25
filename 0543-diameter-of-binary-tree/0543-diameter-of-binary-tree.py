# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = [0]

        def visina(node):
            if not node:
                return 0
            levo = visina(node.left)
            desno = visina(node.right)

            best[0] = max(best[0], levo + desno)

            return 1 + max(levo, desno)

        visina(root)
        return best[0]