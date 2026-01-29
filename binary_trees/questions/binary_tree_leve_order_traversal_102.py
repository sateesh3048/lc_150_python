from typing import Optional
from typing import List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list
# Definition for a binary tree node.
from   collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
       pass
    def level_order_by_iteration(self, root: Optional[TreeNode]) -> List[List[int]]:
      pass

#TC: 1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [[3],[9,20],[15,7]])


#TC: 2
root = gen_binary_tree([1])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [[1]])

#TC: 3
root = gen_binary_tree([])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [])
