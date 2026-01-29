# Definition for a binary tree node.
from typing import Optional, List
from collections import deque
from binary_tree_module import gen_binary_tree
from comparision_module import compare


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
      pass


#TC-1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution = Solution()
res = solution.averageOfLevels(root)
compare(res, [3.00000,14.50000,11.00000])

#TC-2
root = gen_binary_tree([3,9,20,15,7])
solution = Solution()
res = solution.averageOfLevels(root)
compare(res, [3.00000,14.50000,11.00000])