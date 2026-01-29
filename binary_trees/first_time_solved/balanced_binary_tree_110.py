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
        result = self.dfs(root)
        return result != -1

    def dfs(self, root):
        if not root: return 0

        left_height = self.dfs(root.left)
        if left_height == -1:
            return -1

        right_height = self.dfs(root.right)
        if right_height == -1:
            return -1

        if abs(left_height-right_height) > 1:
            return -1

        return 1+max(left_height, right_height)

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

