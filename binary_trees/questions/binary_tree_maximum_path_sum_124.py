from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import compare
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        pass

#TC-1
solution = Solution()
root = gen_binary_tree([1,2,3])
act_res = solution.maxPathSum(root)
compare(act_res, 6)

#TC-2
solution = Solution()
root = gen_binary_tree([-10,9,20,None,None,15,7])
act_res = solution.maxPathSum(root)
compare(act_res, 42)