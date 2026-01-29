from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def gen_binary_tree(data):
    if not data: return None
    root = TreeNode(data[0])
    dq = deque([root])
    is_left = True

    for ind in range(1,len(data)):
        val = data[ind]
        if val is None:
            if not is_left: dq.popleft()
            is_left = not is_left
            continue

        parent = dq[0]
        new_node = TreeNode(val)
        if is_left:
            parent.left = new_node
        else:
           parent.right = new_node
           dq.popleft()
        dq.append(new_node)
        is_left = not is_left
    return root

def generate_level_order_list_from_tree(root):
    if not root: return []
    queue = deque([root])
    data = []
    while queue:
        node = queue.popleft()
        if node:
            data.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    return data
