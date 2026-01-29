from typing import Optional
from binary_tree_module import gen_binary_tree, generate_level_order_list_from_tree
from comparision_module import compare

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

# TC-1
root = gen_binary_tree([1,2,5,3,4,None,6])
solution = Solution()
solution.flatten(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [1,None,2,None,3,None,4,None,5,None,6])

# TC-2
root = gen_binary_tree([])
solution = Solution()
solution.flatten(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [])

# TC-2
root = gen_binary_tree([0])
solution = Solution()
solution.flatten(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [0])
