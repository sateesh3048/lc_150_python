from typing import Optional

from pydantic.json import deque

from collections import  deque
from binary_tree_module import  gen_binary_tree
from comparision_module import  compare_list
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.max_depth(root, 0)
    def max_depth(self, root, level):
        if not root: return level
        left_depth = self.max_depth(root.left, level+1)
        right_depth = self.max_depth(root.right, level+1)
        return left_depth if left_depth >= right_depth else right_depth
    def max_depth_by_iteration(self, root: Optional[TreeNode]):
        if not root: return 0
        level = 0
        queue = deque([root])
        while queue:
            level_size = len(queue)
            level += 1
            for _ in range(level_size):
                node = queue.popleft()
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)
        return level


#Tc:1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution= Solution()
act = solution.max_depth_by_iteration(root)
compare_list(act, 3)

#Tc:2
root = gen_binary_tree([1,None,2])
act = solution.max_depth_by_iteration(root)
compare_list(act, 2)

#Tc: 3 No Data
root = gen_binary_tree([])
solution= Solution()
act = solution.max_depth_by_iteration(root)
compare_list(act, 0)

#Tc: 4 Single Node
root = gen_binary_tree([1])
solution= Solution()
act = solution.max_depth_by_iteration(root)
compare_list(act, 1)

#Tc: 5 Two Nodes
root = gen_binary_tree([1, None, 2])
solution= Solution()
act = solution.max_depth_by_iteration(root)
compare_list(act, 2)

#Tc: 6 Right Skewed Tree
root = gen_binary_tree([1, None, 2, None, 3, None, 4,  None, 5])
solution= Solution()
act = solution.max_depth_by_iteration(root)
compare_list(act, 5)
