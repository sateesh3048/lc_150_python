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
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return None
        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return root

    def invertTreeByRec(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return None

        #Swapping nodes
        temp = root.left
        root.left = root.right
        root.right = temp

        self.invertTreeByRec(root.left)
        self.invertTreeByRec(root.right)
        return root



# TC-1
root = gen_binary_tree([4,2,7,1,3,6,9])
solution = Solution()
res = solution.invertTree(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [4,7,2,9,6,3,1])

# TC-2
root = gen_binary_tree([2,1,3])
solution = Solution()
res = solution.invertTree(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [2,3,1])

# TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.invertTree(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [])

# TC-4
root = gen_binary_tree([1,None,3,4,5])
solution = Solution()
res = solution.invertTree(root)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [1,3,5,4])
