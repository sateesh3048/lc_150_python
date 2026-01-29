from binary_tree_module import  gen_binary_tree
from comparision_module import compare
from typing import  Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
      pass

#TC-1
solution = Solution()
root = gen_binary_tree([3,9,20,None,None,15,7])
act_res = solution.isBalanced(root)
compare(act_res, True)

#TC-2
solution = Solution()
root = gen_binary_tree([1,2,2,3,3,None,None,4,4])
act_res = solution.isBalanced(root)
compare(act_res, False)

#TC-2
solution = Solution()
root = gen_binary_tree([])
act_res = solution.isBalanced(root)
compare(act_res, True)

