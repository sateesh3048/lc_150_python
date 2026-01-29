import sys
from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import compare
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = -sys.maxsize-1
        self.dfs(root)
        return self.max_sum
    def dfs(self, node):
        if not node: return None
        if not node.left and not node.right:
            self.max_sum = max(self.max_sum, node.val)
            return node.val
        cur_sum = node.val
        res = [node.val]
        if node.left:
            left = self.dfs(node.left)
            res.append(left)
            res.append(left+node.val)
            cur_sum += left
        if node.right:
            right = self.dfs(node.right)
            res.append(right)
            res.append(right+node.val)
            cur_sum += right
        res.append(cur_sum)
        cur_max_val = max(res)
        self.max_sum = max(self.max_sum, cur_max_val)
        return cur_max_val

#TC-1
solution = Solution()
root = gen_binary_tree([1,2,3])
act_res = solution.maxPathSum(root)
compare(act_res, 6)

#TC-2
solution = Solution()
root = gen_binary_tree([-10,9,20,None,None,15,7])
act_res = solution.maxPathSum(root)
compare(act_res, 42)

#TC-3
solution = Solution()
root = gen_binary_tree([-10,-23, 4])
act_res = solution.maxPathSum(root)
compare(act_res, 4)

#TC-4
solution = Solution()
root = gen_binary_tree([-10,-23, -4])
act_res = solution.maxPathSum(root)
compare(act_res, -4)

#TC-5
solution = Solution()
root = gen_binary_tree([10])
act_res = solution.maxPathSum(root)
compare(act_res, 10)