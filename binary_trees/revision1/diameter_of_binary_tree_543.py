from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
      self.max_depth = 0
      self.max_diameter(root)
      return self.max_depth
    def max_diameter(self, root):
        if not root: return 0
        left = self.max_diameter(root.left)
        right = self.max_diameter(root.right)
        depth = left + right
        self.max_depth = max(self.max_depth, depth)
        return 1+ max(left, right)


#TC:1
root = gen_binary_tree([1,2,3,4,5])
solution = Solution()
res = solution.diameterOfBinaryTree(root)
compare_list(res, 3)

#TC:2
root = gen_binary_tree([1,2])
solution = Solution()
res = solution.diameterOfBinaryTree(root)
compare_list(res, 1)


#TC:3
root = gen_binary_tree([1])
solution = Solution()
res = solution.diameterOfBinaryTree(root)
compare_list(res, 0)

#TC:3
root = gen_binary_tree([])
solution = Solution()
res = solution.diameterOfBinaryTree(root)
compare_list(res, 0)