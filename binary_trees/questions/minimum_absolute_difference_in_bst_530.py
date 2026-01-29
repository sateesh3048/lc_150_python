# Definition for a binary tree node.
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
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        min_diff = float('inf')
        que = deque([root])
        while que:
            node = que.popleft()
            if node.left:
                min_diff = min(min_diff, abs(node.val - node.left.val))
                que.append(node.left)
            if node.right:
                min_diff = min(min_diff, abs(node.right.val - node.val))
                que.append(node.right)
        return min_diff


#TC-1
root = gen_binary_tree([4,2,6,1,3])
solution = Solution()
res = solution.getMinimumDifference(root)
compare(res, 1)

#TC-2
root = gen_binary_tree([1,0,48,None,None,12,49])
solution = Solution()
res = solution.getMinimumDifference(root)
compare(res, 1)

#TC-3
root = gen_binary_tree([1,None,5,3])
solution = Solution()
res = solution.getMinimumDifference(root)
compare(res, 2)