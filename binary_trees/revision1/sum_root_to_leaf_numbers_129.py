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

    def dfs(self, node, sum):
        if not node: return 0
        sum = sum*10+node.val
        if not node.left and not node.right:
            return sum
        return self.dfs(node.left, sum)+self.dfs(node.right, sum)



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
