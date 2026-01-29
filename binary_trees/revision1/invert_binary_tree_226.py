from typing import Optional
from binary_tree_module import gen_binary_tree, generate_level_order_list_from_tree
from comparision_module import compare
# Definition for a binary tree node.
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return None
        queue = deque([root])
        while queue:
            node = queue.popleft()
            node.left, node.right = node.right, node.left
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root

    def invert_tree_by_recursion(self, node: Optional[TreeNode]) -> Optional[TreeNode]:
        if not node: return None
        node.left, node.right = node.right, node.left
        self.invert_tree_by_recursion(node.left)
        self.invert_tree_by_recursion(node.right)
        return node





# TC-1
root = gen_binary_tree([4,2,7,1,3,6,9])
solution = Solution()
res = solution.invert_tree_by_recursion(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [4,7,2,9,6,3,1])

# TC-2
root = gen_binary_tree([2,1,3])
solution = Solution()
res = solution.invert_tree_by_recursion(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [2,3,1])

# TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.invert_tree_by_recursion(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [])
