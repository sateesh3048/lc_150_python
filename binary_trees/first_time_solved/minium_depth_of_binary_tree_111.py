# Definition for a binary tree node.
from typing import Optional
from collections import  deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        min_depth = 0
        queue = deque([root])
        while queue:
            level_size = len(queue)
            min_depth += 1
            for _ in range(level_size):
                node = queue.popleft()
                if not node.left and not node.right:
                    return min_depth
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return min_depth