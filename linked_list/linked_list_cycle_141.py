from typing import Optional
#Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

root = ListNode(3)
root.next = ListNode(2)
first_node = root.next
first_node.next = ListNode(0)
first_node.next.next = ListNode(-4)
first_node.next.next.next = first_node

obj = Solution()
print(obj.hasCycle(root))

root1 = ListNode(2)
root1.next = ListNode(3)
root1.next.next = ListNode(4)
root1.next.next.next = ListNode(5)

print(obj.hasCycle(root1))
