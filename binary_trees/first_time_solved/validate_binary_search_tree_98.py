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
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.validate_bst(root, float('-inf'), float('inf'))
    def validate_bst(self, root, low, high):
        if not root: return True
        if not(low < root.val < high):
            return False
        return self.validate_bst(root.left, low, root.val) and self.validate_bst(root.right, root.val, high)

#
#TC-1
root = gen_binary_tree([5,1,4,None,None,3,6])
solution = Solution()
res = solution.isValidBST(root)
compare(res, False)
#
# TC-2
root = gen_binary_tree([2, 2, 2])
solution = Solution()
res = solution.isValidBST(root)
compare(res, False)

# TC-3
root = gen_binary_tree([10, 5, 15, 3,7,8,20])
solution = Solution()
res = solution.isValidBST(root)
compare(res, False)

# TC-4
root = gen_binary_tree([2,1,3])
solution = Solution()
res = solution.isValidBST(root)
compare(res, True)

# TC-5
root = gen_binary_tree([3,1,5,0,2,4,6])
solution = Solution()
res = solution.isValidBST(root)
compare(res, True)

        
        