from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def reverse(root):
    prev_node = None
    cur_node = root
    while cur_node:
        next_node = cur_node.next
        cur_node.next = prev_node
        prev_node = cur_node
        cur_node = next_node
        if cur_node == None:
            return prev_node
    return None


root = ListNode(1)
root.next = ListNode(2)
root.next.next = ListNode(3)
root.next.next.next = ListNode(4)
root.next.next.next.next = ListNode(5)
root = reverse(root)
print(root)
