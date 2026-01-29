from typing import Optional
from binary_tree_module import gen_binary_tree
from comparision_module import compare
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        if not self.stack: return 0
        node = self.stack.pop()
        if node.right:
            self._push_left(node.right)
        return node.val




    def hasNext(self) -> bool:
        return len(self.stack) > 0
#TC-1
root = gen_binary_tree([7, 3, 15, None, None, 9, 20])
obj = BSTIterator(root)
compare(obj.next(), 3)
compare(obj.hasNext(), True)
compare(obj.next(), 7)
compare(obj.hasNext(), True)
compare(obj.next(), 9)
compare(obj.hasNext(), True)
compare(obj.next(), 15)
compare(obj.hasNext(), True)
compare(obj.next(), 20)
compare(obj.hasNext(), False)

#TC-2
root = gen_binary_tree([])
obj = BSTIterator(root)
compare(obj.next(), 0)
