from typing import Optional, List
from binary_tree_module import gen_binary_tree
from comparision_module import compare


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        pass


# TC-1
root = gen_binary_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
solution = Solution()
res = solution.pathSum(root, 22)
compare(res, [[5, 4, 11, 2], [5, 8, 4, 5]])

# TC-2
root = gen_binary_tree([1, 2, 3])
solution = Solution()
res = solution.pathSum(root, 5)
compare(res, [])

# TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.pathSum(root, 0)
compare(res, [])

# TC-4
root = gen_binary_tree([1])
solution = Solution()
res = solution.pathSum(root, 1)
compare(res, [1])

# TC-5
root = gen_binary_tree([1])
solution = Solution()
res = solution.pathSum(root, 10)
compare(res, [])

# TC-6
root = gen_binary_tree([5, -3, -4])
solution = Solution()
res = solution.pathSum(root, 1)
compare(res, [5, -3])

# TC-7
root = gen_binary_tree([5, -4, -4])
solution = Solution()
res = solution.pathSum(root, 1)
compare(res, [[5, -4], [5, -4]])
