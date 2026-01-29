from typing import Optional, List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
      nums = []
      self.in_order(root, nums)
      return nums

    def in_order(self, root:Optional[TreeNode], nums: List[int]):
        if not root: return None
        self.in_order(root.left, nums)
        nums.append(root.val)
        self.in_order(root.right, nums)

    def in_order_by_iteration(self, root):
        if not root: return []
        nums = []
        stack = [(root,False)]
        while stack:
            node, is_visited = stack.pop()
            if is_visited:
               nums.append(node.val)
            else:
                if node.right:
                    stack.append((node.right, False))
                stack.append((node, True))
                if node.left:
                    stack.append((node.left, False))

        return nums


solution = Solution()
#Tc:1
root = gen_binary_tree([1,2,3,4,5,6,7])
act_list = solution.in_order_by_iteration(root)
compare_list(act_list, [4,2,5,1,6,3,7])

#Tc:2
root = gen_binary_tree([1,None,2,3])
act_list = solution.in_order_by_iteration(root)
compare_list(act_list, [1,3,2])

#Tc:3
root = gen_binary_tree([])
act_list = solution.in_order_by_iteration(root)
compare_list(act_list, [])

#Tc:4
root = gen_binary_tree([1])
act_list = solution.in_order_by_iteration(root)
compare_list(act_list, [1])