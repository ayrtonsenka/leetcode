"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        if not root:
            return 0
        level = [root]
        dubina = 0

        while level:
            dubina += 1
            level = [cvor for node in level for cvor in node.children]
        return dubina