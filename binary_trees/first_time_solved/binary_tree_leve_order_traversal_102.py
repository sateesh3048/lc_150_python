from typing import Optional
from typing import List
from binary_tree_module import gen_binary_tree
from comparision_module import compare_list
# Definition for a binary tree node.
from   collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []
        self.level_order_traversal(root, 0, result)
        return result

    def level_order_traversal(self, root, level, result):
        if not root: return
        if len(result) == level:
            result.append([])

        result[level].append(root.val)
        self.level_order_traversal(root.left, level+1, result)
        self.level_order_traversal(root.right, level+1, result)

    def level_order_by_iteration(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        queue = deque([root])
        result = []
        while queue:
            level_size = len(queue)
            cur = []
            for _ in range(level_size):
                node = queue.popleft()
                cur.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(cur)
        return  result


#TC: 1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [[3],[9,20],[15,7]])


#TC: 2
root = gen_binary_tree([1])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [[1]])

#TC: 3
root = gen_binary_tree([])
solution = Solution()
result = solution.levelOrder(root)
compare_list(result, [])
