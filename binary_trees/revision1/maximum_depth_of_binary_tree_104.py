from typing import Optional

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
      if not root: return 0
      return self.tree_height(root)
    def tree_height(self, root):
        if not root: return 0
        left = self.tree_height(root.left)
        right = self.tree_height(root.right)
        return 1 + max(left, right)
    def max_depth_by_iteration(self, root: Optional[TreeNode]):
        if not root: return 0
        queue = deque([root])
        count = 0
        while queue:
            level_size = len(queue)
            count += 1
            for _ in range(level_size):
                node= queue.popleft()
                if node.left:  queue.append(node.left)
                if node.right: queue.append(node.right)
        return count



#Tc:1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution= Solution()
act = solution.maxDepth(root)
compare_list(act, 3)

#Tc:2
root = gen_binary_tree([1,None,2])
act = solution.maxDepth(root)
compare_list(act, 2)

#Tc: 3 No Data
root = gen_binary_tree([])
solution= Solution()
act = solution.maxDepth(root)
compare_list(act, 0)

#Tc: 4 Single Node
root = gen_binary_tree([1])
solution= Solution()
act = solution.maxDepth(root)
compare_list(act, 1)

#Tc: 5 Two Nodes
root = gen_binary_tree([1, None, 2])
solution= Solution()
act = solution.maxDepth(root)
compare_list(act, 2)

#Tc: 6 Right Skewed Tree
root = gen_binary_tree([1, None, 2, None, 3, None, 4,  None, 5])
solution= Solution()
act = solution.maxDepth(root)
compare_list(act, 5)
