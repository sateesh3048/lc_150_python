from typing import Optional
from collections import deque
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root: return []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            prev_node = None
            for _ in range(level_size):
                cur_node = queue.popleft()
                if cur_node.left:
                    queue.append(cur_node.left)
                if cur_node.right:
                    queue.append(cur_node.right)

                if prev_node:
                    prev_node.next = cur_node
                prev_node = cur_node
        return root

# #TC-1
# node_7 = Node(7)
# node_4 = Node(4)
# node_5 = Node(5)
# node_2 = Node(2, left=node_4, right=node_5)
# node_3 = Node(3, right=node_7)
# root = Node(1, left=node_2, right=node_3)
# solution = Solution()
# result = solution.connect(root)
#
# res = []
# res_root_1 = result
#


