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
        data = []
        self.pre_order(root, data)
        return data

    def pre_order(self, root, data):
        if not root: return
        data.append(root.val)
        self.pre_order(root.left, data)
        self.pre_order(root.right, data)

    def pre_order_iteration(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        ary = []
        stack = [root]
        while stack:
            node = stack.pop()
            ary.append(node.val)
            if node.right:
              stack.append(node.right)
            if node.left:
              stack.append(node.left)
        return ary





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