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
        if not root: return 0
        left_count = self.left_height(root)
        right_count = self.right_height(root)
        if left_count == right_count:
            return (1 << left_count)-1
        else:
            return 1 + self.countNodes(root.left) + self.countNodes(root.right)

    @staticmethod
    def left_height(node):
        height = 0
        while node:
            node = node.left
            height += 1
        return height

    @staticmethod
    def right_height(node):
        height = 0
        while node:
            node = node.right
            height += 1
        return height

    def countNodesGeneralApproach(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        que = deque([root])
        count = 0
        while que:
            level_size = len(que)
            count += level_size
            for _ in range(level_size):
                node = que.popleft()
                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
        return count

    def countNodesByRecursion(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        left = self.countNodesByRecursion(root.left)
        right = self.countNodesByRecursion(root.right)
        return 1 + (left + right)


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
