from typing import Optional
from  typing import List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list
from collections import  deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
      pass
    def pre_order_iteration(self, root: Optional[TreeNode]) -> List[int]:
      pass




solution = Solution()

#Tc:1
root = gen_binary_tree([1,None,2,3])
act_list = solution.pre_order_iteration(root)
compare_list(act_list, [1,2,3])

#Tc:2
root = gen_binary_tree([1,2,3,4,5,None,8,None,None,6,7,9])
act_list = solution.pre_order_iteration(root)
compare_list(act_list, [1,2,4,5,6,7,3,8,9])

#Tc:3
root = gen_binary_tree([])
act_list = solution.pre_order_iteration(root)
compare_list(act_list, [])

#Tc:4
root = gen_binary_tree([1])
act_list = solution.pre_order_iteration(root)
compare_list(act_list, [1])