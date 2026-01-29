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

    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root.val == p.val or root.val == q.val: return root
        left = self.lowestCommonAncestor(root.left,p, q)
        right = self.lowestCommonAncestor(root.right,p, q)
        if left and right:
            return root

        return left if left else right
    def lowestCommonAncestorByRecurssion(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
      pass
# TC-1
root = gen_binary_tree([6,2,8,0,4,7,9,None,None,3,5])
solution = Solution()
res = solution.lowestCommonAncestor(root, TreeNode(2),TreeNode(8))
compare(res.val, 6)
# TC-2
root = gen_binary_tree([6,2,8,0,4,7,9,None,None,3,5])
solution = Solution()
res = solution.lowestCommonAncestor(root, TreeNode(2),TreeNode(4))
compare(res.val, 2)
# TC-3
root = gen_binary_tree([2,1])
solution = Solution()
res = solution.lowestCommonAncestor(root, TreeNode(2),TreeNode(1))
compare(res.val, 2)
