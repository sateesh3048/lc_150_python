from  typing import Optional
from binary_tree_module import gen_binary_tree, generate_level_order_list_from_tree
from comparision_module import  compare
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root: return TreeNode(val)
        node = root
        while node:
            if val < node.val:
                if node.left:
                  node = node.left
                else:
                  node.left = TreeNode(val)
                  return root
            else:
                if node.right:
                  node = node.right
                else:
                  node.right = TreeNode(val)
                  return root
        return root

    def insert_into_bst_recursion(self, root: Optional[TreeNode], val: int):
        if not root: return TreeNode(val)
        if val < root.val:
          root.left = self.insert_into_bst_recursion(root.left, val)
        else:
            root.right = self.insert_into_bst_recursion(root.right, val)
        return root


#TC-1
root = gen_binary_tree([4,2,7,1,3])
solution = Solution()
res=solution.insert_into_bst_recursion(root, 5)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [4,2,7,1,3,5])

#TC-2
root = gen_binary_tree([40,20,60,10,30,50,70])
solution = Solution()
res=solution.insert_into_bst_recursion(root, 25)
print(res)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [40,20,60,10,30,50,70,25])

#TC-3
root = gen_binary_tree([4,2,7,1,3,None,None,None,None,None,None])
solution = Solution()
res=solution.insert_into_bst_recursion(root, 5)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [4,2,7,1,3,5])
#TC-4
root = gen_binary_tree([4,None,10])
solution = Solution()
res=solution.insert_into_bst_recursion(root, 2)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [4,2,10])

#TC-5
root = gen_binary_tree([10,4])
solution = Solution()
res=solution.insert_into_bst_recursion(root, 20)
res_list = generate_level_order_list_from_tree(res)
compare(res_list, [10,4,20])

#TC-6
# root = gen_binary_tree([8, None, 55, None, None, 39, None, 11, None, None,None, None, 23])
# solution = Solution()
# res=solution.insertIntoBST(root, 4)
# res_list = generate_level_order_list_from_tree(res)
# compare(res_list, [8, 4, 55, 39, None, 11, None, None, 23])