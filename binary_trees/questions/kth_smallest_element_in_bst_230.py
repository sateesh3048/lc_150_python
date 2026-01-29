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
      pass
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