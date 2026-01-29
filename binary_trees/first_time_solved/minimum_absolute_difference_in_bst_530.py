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
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        return self.dfs(root)
    def dfs(self, node):
        if not node: return 0
        if not node.left and not node.right:
            return node.val
        left = self.dfs(node.left)
        right = self.dfs(node.right)
        return min(abs(left), abs(right),
             abs(node.val - left),
             abs(right - node.val)
        )

#TC-1
root = gen_binary_tree([4,2,6,1,3])
solution = Solution()
res = solution.getMinimumDifference(root)
compare(res, 1)

#TC-2
root = gen_binary_tree([1,0,48,None,None,12,49])
solution = Solution()
res = solution.getMinimumDifference(root)
compare(res, 1)