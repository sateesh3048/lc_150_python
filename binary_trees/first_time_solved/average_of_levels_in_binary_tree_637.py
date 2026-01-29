# Definition for a binary tree node.
from typing import Optional, List
from collections import deque
from binary_tree_module import gen_binary_tree
from comparision_module import compare
from collections import defaultdict


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        if not root: return []
        queue = deque([root])
        avg_vals = []
        while queue:
            total = 0
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.popleft()
                total += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            avg_vals.append(total / level_size)
        return avg_vals

    def average_of_levels_by_recursion(self, root):
       results = defaultdict(lambda: [0,0])
       self.dfs(root, 0, results)
       return [total/nodes_count for total, nodes_count in results.values()]

    def dfs(self, node, level, results):
        if not node: return
        results[level][0] += node.val
        results[level][1] += 1
        self.dfs(node.left, level+1, results)
        self.dfs(node.right, level + 1, results)

    def average_of_levels_by_recursion_second_approach(self, root):
      sums = []
      counts =[]
      self.dfs_second_approach(root, 0, sums, counts)
      return [total/nodes_count for total, nodes_count in zip(sums, counts)]

    def dfs_second_approach(self, node, level, sums, counts):
        if not node: return
        if len(sums)==level: # Visiting first node in this level. so add it to sums and counts
          sums.append(node.val)
          counts.append(1)
        else: # if the sum value and count value already exist then sum it up on top of it.
            sums[level] += node.val
            counts[level] += 1
        self.dfs_second_approach(node.left, level + 1, sums, counts)
        self.dfs_second_approach(node.right, level + 1, sums, counts)




#TC-1
root = gen_binary_tree([3,9,20,None,None,15,7])
solution = Solution()
res = solution.average_of_levels_by_recursion(root)
compare(res, [3.00000,14.50000,11.00000])

#TC-2
root = gen_binary_tree([3,9,20,15,7])
solution = Solution()
res = solution.average_of_levels_by_recursion(root)
compare(res, [3.00000,14.50000,11.00000])