from typing import Optional
from collections import deque
from binary_tree_module import gen_binary_tree
from comparision_module import compare
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pass

# TC-1
p = gen_binary_tree([1, 2, 3])
q = gen_binary_tree([1, 2, 3])
solution = Solution()
res = solution.isSameTree(p,q)
compare(res, True)

# TC-2
p = gen_binary_tree([1, 2])
q = gen_binary_tree([1, None, 2])
solution = Solution()
res = solution.isSameTree(p,q)
compare(res, False)

# TC-3
p = gen_binary_tree([1,2,1])
q = gen_binary_tree([1, 1, 2])
solution = Solution()
res = solution.isSameTree(p,q)
compare(res, False)

# TC-4
p = gen_binary_tree([1])
q = gen_binary_tree([1])
solution = Solution()
res = solution.isSameTree(p,q)
compare(res, True)
