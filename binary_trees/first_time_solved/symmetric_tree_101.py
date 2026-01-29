from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import compare
from collections import deque
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        queue = deque([(root.left, root.right)])
        while queue:
            left, right = queue.popleft()
            if not left and not right: continue
            if not left or not right: return False
            if left.val != right.val: return False
            queue.append((left.left, right.right))
            queue.append((left.right, right.left))
        return True
    def is_symmetric_recursion(self, root):
        if not root: return True
        return self.is_mirror(root.left, root.right)

    def is_mirror(self, left, right):
        if not left and not right: return True
        if not left or not right: return False
        return (left.val == right.val) and self.is_mirror(left.left, right.right) and self.is_mirror(left.right, right.left)


#TC-1
root = gen_binary_tree([1,2,2,3,4,4,3])
solution = Solution()
res = solution.is_symmetric_recursion(root)
compare(res, True)

#TC-2
root = gen_binary_tree([1,2,2,None,3,None,3])
solution = Solution()
res = solution.is_symmetric_recursion(root)
compare(res, False)

#TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.is_symmetric_recursion(root)
compare(res, True)


#TC-4
root = gen_binary_tree([1])
solution = Solution()
res = solution.is_symmetric_recursion(root)
compare(res, True)

#TC-5
root = gen_binary_tree([1,2,2,3,None,None,3])
solution = Solution()
res = solution.is_symmetric_recursion(root)
compare(res, True)
