from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import  compare
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        self.res = -1
        self.dfs(root, k)
        return self.res

    def dfs(self, node, k):
        if not node or self.res != -1: return None
        self.dfs(node.left, k)
        self.count += 1
        if self.count == k:
            self.res = node.val
            return self.res
        self.dfs(node.right, k)
        return self.res

#TC-1
root = gen_binary_tree([3,1,4,None,2])
solution = Solution()
res = solution.kthSmallest(root, 1)
compare(res, 1)

#TC-2
root = gen_binary_tree([5,3,6,2,4,None,None,1])
solution = Solution()
res = solution.kthSmallest(root, 3)
compare(res, 3)

#TC-3
root = gen_binary_tree([5])
solution = Solution()
res = solution.kthSmallest(root, 1)
compare(res, 5)

#TC-4
root = gen_binary_tree([5,1])
solution = Solution()
res = solution.kthSmallest(root, 2)
compare(res, 5)

#TC-5
root = gen_binary_tree([5, None, 10])
solution = Solution()
res = solution.kthSmallest(root, 1)
compare(res, 5)


#TC-6
root = gen_binary_tree([5, 3, 10])
solution = Solution()
res = solution.kthSmallest(root, 4)
compare(res, -1)