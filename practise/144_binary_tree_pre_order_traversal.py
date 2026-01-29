from  typing import Optional, List
from binary_trees.first_time_solved.binary_tree_module import gen_binary_tree
from comparision_module import compare
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        data = []
        stack = [root]
        while stack:
            node = stack.pop()
            data.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return data

#TC-1
root = gen_binary_tree([1,None,2,3])
solution=Solution()
res=solution.preorderTraversal(root)
compare(res, [1,2,3])

#TC-2
root = gen_binary_tree([1,2,3,4,5,None,8,None,None,6,7,9])
solution=Solution()
res=solution.preorderTraversal(root)
compare(res, [1,2,4,5,6,7,3,8,9])

#TC-3
root = gen_binary_tree([])
solution=Solution()
res=solution.preorderTraversal(root)
compare(res, [])