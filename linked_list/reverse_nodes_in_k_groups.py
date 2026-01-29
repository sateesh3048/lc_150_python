# Definition for singly-linked list.
from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy_node = ListNode(0, head)
        prev_group_end  = dummy_node
        curr = head

        while self.sufficient_nodes_present(curr, k):
            reversed_head, next_group_start  = self.rev(curr, k)
            prev_group_end.next = reversed_head
            prev_group_end  = curr
            curr = next_group_start
        return dummy_node.next


    def rev(self, curr: Optional[ListNode], k: int):
        prev = None
        cnt = 1
        group_start  = curr
        while curr and cnt <= k:
            nxt= curr.next
            curr.next = prev
            prev = curr
            curr = nxt
            cnt += 1
        group_start .next = curr #Assigning right after node

        return prev, curr

    def sufficient_nodes_present(self, curr: Optional[ListNode], k: int):
        tmp = curr
        cnt = 0
        while tmp:
            tmp = tmp.next
            cnt += 1
            if cnt == k:
                return True
        return False

root = ListNode(1)
# root.next = ListNode(2)
# root.next.next = ListNode(3)
# root.next.next.next = ListNode(4)
# root.next.next.next.next = ListNode(5)

#Solution
solution = Solution()
result = solution.reverseKGroup(root, 1)

print(result)