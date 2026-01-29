from typing import  Optional
from typing import  List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list

from sympy import postorder_traversal


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:

    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        self.postorder_traversal(root, result)
        return result

    def postorder_traversal(self, cur, result):
        if not cur: return
        self.postorder_traversal(cur.left, result)
        self.postorder_traversal(cur.right, result)
        result.append(cur.val)

    def postorder_iteration(self, root):
        if not root: return []
        result = []
        stack = [(root,False)]
        while stack:
            node, visited = stack.pop()
            if visited:
                result.append(node.val)
            else:
                # Re-push current node as visited
                stack.append((node, True)) # We have to keep this line at the beginning only to update node visited as True why because in post order Left, Right, Val. Since it is stack we have to do in reverse order i.e val, right, left
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                  stack.append((node.left, False))


        return  result

solution = Solution()

#Tc:1
root = gen_binary_tree([1,None,2,3])
act_list = solution.postorder_iteration(root)
compare_list(act_list, [3,2,1])

#Tc:2
root = gen_binary_tree([1,2,3,4,5,None,8,None,None,6,7,9])
act_list = solution.postorder_iteration(root)
compare_list(act_list, [4,6,7,5,2,9,8,3,1])

#Tc:3
root = gen_binary_tree([])
act_list = solution.postorder_iteration(root)
compare_list(act_list, [])

#Tc:4
root = gen_binary_tree([1])
act_list = solution.postorder_iteration(root)
compare_list(act_list, [1])
