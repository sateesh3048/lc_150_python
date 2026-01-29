from typing import Optional
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        else:
            return None
        # Phase 2: Find cycle entrance
        fast = head
        while slow != fast:
            slow = slow.next
            fast = fast.next
        return slow
root = ListNode(3)
root.next = ListNode(2)
first_node = root.next
first_node.next = ListNode(0)
first_node.next.next = ListNode(-4)
first_node.next.next.next = first_node

obj = Solution()
starting_node = obj.detectCycle(root)
print(starting_node.val)
