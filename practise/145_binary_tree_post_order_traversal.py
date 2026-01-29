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
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        data = []
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if visited:
                data.append(node.val)
            else:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
        return data

#TC-1
root = gen_binary_tree([1,None,2,3])
solution=Solution()
res=solution.postorderTraversal(root)
compare(res, [3,2,1])

#TC-2
root = gen_binary_tree([1,2,3,4,5,None,8,None,None,6,7,9])
solution=Solution()
res=solution.postorderTraversal(root)
compare(res, [4,6,7,5,2,9,8,3,1])