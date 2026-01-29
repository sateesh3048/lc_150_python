from typing import Optional, List
from collections import deque
from binary_tree_module import gen_binary_tree
from comparision_module import compare
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        res = []
        que = deque([root])
        while que:
            level_size = len(que)
            for i in range(level_size):
                node = que.popleft()
                if node.left:  que.append(node.left)
                if node.right: que.append(node.right)
                if i == level_size-1: res.append(node.val)
        return res

    def rightSideViewRecursion(self, root: Optional[TreeNode]) -> List[int]:
        self.result = []
        self.dfs(root, 0)
        return self.result

    def dfs(self, node,level):
        if not node: return
        if level == len(self.result):
            self.result.append(node.val)
        self.dfs(node.right, level+1)
        self.dfs(node.left, level+1)

# TC-1
root = gen_binary_tree([1,2,3,None,5,None,4])
solution = Solution()
act_res = solution.rightSideViewRecursion(root)
compare(act_res, [1,3,4])

# TC-2
root = gen_binary_tree([1,2,3,4,None,None,None,5])
solution = Solution()
act_res = solution.rightSideViewRecursion(root)
compare(act_res, [1,3,4,5])

# TC-3
root = gen_binary_tree([1,None,3])
solution = Solution()
act_res = solution.rightSideViewRecursion(root)
compare(act_res, [1,3])

# TC-4
root = gen_binary_tree([])
solution = Solution()
act_res = solution.rightSideViewRecursion(root)
compare(act_res, [])
