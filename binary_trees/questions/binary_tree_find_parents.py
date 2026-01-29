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
    def find_parents(self, root: Optional[TreeNode], exp) -> List:
        parents = self.dfs(root, 4)
        print("parents", parents)
        return parents

    def dfs(self, root: Optional[TreeNode], exp):
        if not root: return None
        if root.val == exp:
            return [root.val]
        left = self.dfs(root.left, exp)
        if left:
            left.append(root.val)
            return left
        right = self.dfs(root.right, exp)
        if right:
            right.append(root.val)
            return right
        return None


# TC-1
root = gen_binary_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
solution = Solution()
res = solution.find_parents(root, 4)
compare(res, [4,2,6])
