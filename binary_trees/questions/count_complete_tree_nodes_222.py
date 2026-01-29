from typing import Optional
from collections import deque
import math

from dask.array import left_shift

from binary_tree_module import gen_binary_tree
from comparision_module import compare


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    #in complete binary tree except last level remaining levels are completely full.
    #In last level elements are filled from left to right.
    # if both left mose and right most nodes are equal then it's a full binary tree which return immediately.
    # else we are going to check nodes count in the next level.
    def countNodes(self, root: Optional[TreeNode]) -> int:
      pass

    def countNodesGeneralApproach(self, root: Optional[TreeNode]) -> int:
        pass

    def countNodesByRecursion(self, root: Optional[TreeNode]) -> int:
        pass


# TC-1
root = gen_binary_tree([1, 2, 3, 4, 5, 6])
solution = Solution()
act_res = solution.countNodes(root)
compare(act_res, 6)

# TC-2
root = gen_binary_tree([])
solution = Solution()
act_res = solution.countNodes(root)
compare(act_res, 0)

# TC-3
root = gen_binary_tree([1])
solution = Solution()
act_res = solution.countNodes(root)
compare(act_res, 1)

# TC-4
root = gen_binary_tree([10, 1])
solution = Solution()
act_res = solution.countNodes(root)
compare(act_res, 2)
