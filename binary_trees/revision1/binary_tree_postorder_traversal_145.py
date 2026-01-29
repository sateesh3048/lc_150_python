from typing import  Optional
from typing import  List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:

    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        return self.postorder_traversal(root, [])


    def postorder_traversal(self, cur, res):
        if not cur: return res
        self.postorder_traversal(cur.left,res)
        self.postorder_traversal(cur.right,res)
        res.append(cur.val)
        return res

    def postorder_iteration(self, root):
        if not root: return []
        stack = [(root, False)]
        res = []
        while stack:
            node, visited = stack.pop()
            if visited:
                res.append(node.val)
            else:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
        return res

solution = Solution()

#Tc:1
root = gen_binary_tree([1,None,2,3])
act_list = solution.postorder_iteration(root)
compare_list(act_list, [3,2,1])

#Tc:2
root = gen_binary_tree([1,2,3,4,5,None,8,None,None,6,7,9])
act_list = solution.postorderTraversal(root)
compare_list(act_list, [4,6,7,5,2,9,8,3,1])

#Tc:3
root = gen_binary_tree([])
act_list = solution.postorderTraversal(root)
compare_list(act_list, [])

#Tc:4
root = gen_binary_tree([1])
act_list = solution.postorderTraversal(root)
compare_list(act_list, [1])
