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
        if not p and not q: return True
        if not p or not q: return False
        que = deque([(p,q)])
        while que:
                n1, n2 = que.popleft()
                if not n1 and not n2:
                    continue
                if not n1 or not n2:
                    return False
                if n1.val != n2.val:
                    return False
                que.append((n1.left, n2.left))
                que.append((n1.right, n2.right))
        return True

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
