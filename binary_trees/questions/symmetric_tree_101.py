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
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        pass

#TC-1
root = gen_binary_tree([1,2,2,3,4,4,3])
solution = Solution()
res = solution.isSymmetric(root)
compare(res, True)

#TC-2
root = gen_binary_tree([1,2,2,None,3,None,3])
solution = Solution()
res = solution.isSymmetric(root)
compare(res, False)

#TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.isSymmetric(root)
compare(res, True)


#TC-4
root = gen_binary_tree([1])
solution = Solution()
res = solution.isSymmetric(root)
compare(res, True)

#TC-5
root = gen_binary_tree([1,2,2,3,None,None,3])
solution = Solution()
res = solution.isSymmetric(root)
compare(res, True)
