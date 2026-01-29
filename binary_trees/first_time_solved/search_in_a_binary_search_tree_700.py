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
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root: return None
        while root:
            if root.val == val:
                return root
            elif val < root.val: root = root.left
            else: root = root.right
        return None


# TC-1
root = gen_binary_tree([4, 2, 7, 1, 3])
solution = Solution()
res = solution.searchBST(root, 2)
compare(res.val, 2)

# TC-2
root = gen_binary_tree([4, 2, 7, 1, 3])
solution = Solution()
res = solution.searchBST(root, 5)
compare(res, None)

# TC-3
root = gen_binary_tree([])
solution = Solution()
res = solution.searchBST(root, 5)
compare(res, None)

# TC-4
root = gen_binary_tree([1])
solution = Solution()
res = solution.searchBST(root, 1)
compare(res.val, 1)

# TC-4
root = gen_binary_tree([5, 3])
solution = Solution()
res = solution.searchBST(root, 5)
compare(res.val, 5)

# TC-5
root = gen_binary_tree([5, 3])
solution = Solution()
res = solution.searchBST(root, 3)
compare(res.val, 3)
# TC-6
root = gen_binary_tree([5, None, 8])
solution = Solution()
res = solution.searchBST(root, 5)
compare(res.val, 5)
