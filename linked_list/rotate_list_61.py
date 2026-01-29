# Definition for singly-linked list.
from typing import Optional;
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return head

        # nodes count and find last node
        tail = head
        cnt =1
        while tail.next:
            tail = tail.next
            cnt += 1


        # Find number of rotations required
        rotations = k % cnt
        if rotations==0:
            tail.next = None
            return head

        # connect tail node with head node to make circular linked list
        tail.next = head

        # Now go to find last node and point it to None.
        last_node = head
        for _ in range(cnt - rotations - 1):
            last_node = last_node.next

        new_head = last_node.next # finding new head node
        last_node.next = None # Pointing last node to None.

        return new_head






root = ListNode(1)
# root.next = ListNode(2)
# root.next.next = ListNode(3)
# root.next.next.next = ListNode(4)
# root.next.next.next.next = ListNode(5)

#Solution
solution = Solution()
result = solution.rotateRight(root, 0)
print(result)

