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
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root: return False
        targetSum = targetSum - root.val
        if not root.left and not root.right:
            return targetSum == 0
        return self.hasPathSum(root.left, targetSum) or self.hasPathSum(root.right, targetSum)

#TC-1
root = gen_binary_tree([5,4,8,11,None,13,4,7,2,None,None,None,1])
solution = Solution()
res = solution.hasPathSum(root, 22)
compare(res, True)

#TC-2
root = gen_binary_tree([1,2,3])
solution = Solution()
res = solution.hasPathSum(root, 5)
compare(res, False)

#TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.hasPathSum(root, 0)
compare(res, False)

#TC-4
root = gen_binary_tree([1])
solution = Solution()
res = solution.hasPathSum(root, 1)
compare(res, True)

#TC-5
root = gen_binary_tree([1])
solution = Solution()
res = solution.hasPathSum(root, 10)
compare(res, False)

#TC-6
root = gen_binary_tree([5, -3, -4])
solution = Solution()
res = solution.hasPathSum(root, 1)
compare(res, True)

#TC-7
root = gen_binary_tree([5, -4, -4])
solution = Solution()
res = solution.hasPathSum(root, 1)
compare(res, True)