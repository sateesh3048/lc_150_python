from typing import Optional
from binary_tree_module import gen_binary_tree, generate_level_order_list_from_tree
from comparision_module import compare

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        if not root: return
        stack = [root]
        prev = None
        while stack:
            node = stack.pop()
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
            node.left,node.right=None,None
            if prev: prev.right = node
            prev = node

    def flatten_recursion(self, root: Optional[TreeNode]):
        self.prev = None
        self.dfs(root)

    def dfs(self, node):
        if not node: return
        self.dfs(node.right)
        self.dfs(node.left)

       # Very beautiful solution. First we are going to deep right node.
       # We are taking that last right leaf node(which dont have children) as prev node and saving that right node value in self.previous.
       # Now we are visiting last left leaf node(which dont have children). for that left leaf node on right side we are pointing right leaf node.
       # When you are assuming recursion and applying dfs the last leaf node don't have any childs. So you can create new links for them.
        node.right = self.prev
        node.left = None
        self.prev = node

# TC-1
root = gen_binary_tree([1,2,5,3,4,None,6])
solution = Solution()
solution.flatten_recursion(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [1, 2, 3, 4, 5, 6])

# TC-2
root = gen_binary_tree([])
solution = Solution()
solution.flatten_recursion(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [])

# TC-3
root = gen_binary_tree([0])
solution = Solution()
solution.flatten_recursion(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [0])

# TC-4
root = gen_binary_tree([1,2])
solution = Solution()
solution.flatten_recursion(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [1,2])

# TC-4
root = gen_binary_tree([1,None, 2])
solution = Solution()
solution.flatten_recursion(root)
res_list = generate_level_order_list_from_tree(root)
compare(res_list, [1,2])