from typing import Optional, List
from collections import deque
from collections import defaultdict
from binary_tree_module import gen_binary_tree
from comparision_module import compare
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def level_order_traversal_by_recursion(self, root: Optional[TreeNode]) -> List[int]:
        result = defaultdict(list)
        self.dfs(root, 0, result)
        print(f"result is {result}")
    def dfs(self, node, level, result):
        if not node: return
        result[level].append(node.val)
        self.dfs(node.left, level+1, result)
        self.dfs(node.right, level+1, result)




# TC-1
root = gen_binary_tree([10,8,6,2,4,7,9])
solution = Solution()
act_res = solution.level_order_traversal_by_recursion(root)
