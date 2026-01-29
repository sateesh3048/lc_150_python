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
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        return self.dfs(root, 0)

    def dfs(self, root, cur_sum):
        if not root: return 0
        cur_sum = cur_sum * 10 + root.val
        if not root.left and not root.right:
            return cur_sum
        return self.dfs(root.left, cur_sum) + self.dfs(root.right, cur_sum)


# TC-1
root = gen_binary_tree([1, 2, 3])
solution = Solution()
res = solution.sumNumbers(root)
compare(res, 25)

# TC-2
root = gen_binary_tree([4, 9, 0, 5, 1])
solution = Solution()
res = solution.sumNumbers(root)
compare(res, 1026)

# TC-3
root = gen_binary_tree([1, 2])
solution = Solution()
res = solution.sumNumbers(root)
compare(res, 12)

# TC-4
root = gen_binary_tree([1, None, 4])
solution = Solution()
res = solution.sumNumbers(root)
compare(res, 14)

# TC-5
root = gen_binary_tree([])
solution = Solution()
res = solution.sumNumbers(root)
compare(res, 0)
