# Definition for a binary tree node.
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
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        queue = deque([root])
        left_to_right = True
        res = []
        while queue:
            level_size = len(queue)
            level_info=[]
            for _ in range(level_size):
                node = queue.popleft()
                level_info.append(node.val)
                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)
            if not left_to_right:
                level_info.reverse()
            res.append(level_info)
            left_to_right = not left_to_right
        return res
# TC-1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution = Solution()
act_res = solution.zigzagLevelOrder(root)
compare(act_res, [[3],[20,9],[15,7]])

# TC-2
root = gen_binary_tree([1])
solution = Solution()
act_res = solution.zigzagLevelOrder(root)
compare(act_res, [[1]])

# TC-3
root = gen_binary_tree([1,None,2])
solution = Solution()
act_res = solution.zigzagLevelOrder(root)
compare(act_res, [[1],[2]])


# TC-4
root = gen_binary_tree([])
solution = Solution()
act_res = solution.zigzagLevelOrder(root)
compare(act_res, [])

# TC-5
root = gen_binary_tree([1,2,3,4,5,6,7,8,9,10,11,12,13])
solution = Solution()
act_res = solution.zigzagLevelOrder(root)
compare(act_res, [[1], [3,2], [4,5,6,7],[13,12,11,10,9,8]])