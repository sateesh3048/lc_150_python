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
       while root:
           if (p.val < root.val) and (q.val < root.val):
               root = root.left
           elif (p.val > root.val) and (q.val > root.val):
               root = root.right
           else:
               return root
       return None

    def lowestCommonAncestorByRecurssion(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not  root: return None

        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestorByRecurssion(root.left,p, q)

        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestorByRecurssion(root.right,p, q)

        return root

    # def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
    #     p_parents = self.find_parents(root, p)
    #     q_parents = self.find_parents(root, q)
    #     return next((node for node in p_parents if node in q_parents), None)
    #
    #
    # def find_parents(self, root, exp):
    #     if not root: return None
    #     if root.val == exp:
    #         return [root]
    #     if root.val > exp:
    #        result = self.find_parents(root.left, exp)
    #     else:
    #         result = self.find_parents(root.right, exp)
    #     if result:
    #         result.append(root)
    #         return result
    #     return None
# TC-1
root = gen_binary_tree([6,2,8,0,4,7,9,None,None,3,5])
solution = Solution()
res = solution.lowestCommonAncestorByRecurssion(root, TreeNode(2),TreeNode(8))
compare(res.val, 6)
# TC-2
root = gen_binary_tree([6,2,8,0,4,7,9,None,None,3,5])
solution = Solution()
res = solution.lowestCommonAncestorByRecurssion(root, TreeNode(2),TreeNode(4))
compare(res.val, 2)
# TC-3
root = gen_binary_tree([2,1])
solution = Solution()
res = solution.lowestCommonAncestorByRecurssion(root, TreeNode(2),TreeNode(1))
compare(res.val, 2)
