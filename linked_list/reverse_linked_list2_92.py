from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        dummy_node = ListNode(0, head)
        left_prev = dummy_node
        cur = head

        #Tracking previous and current node till left-1
        for  i in range(1, left):
            left_prev=left_prev.next
            cur =cur.next

        left_node = cur
        prev = None
        for i in range(left, right+1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        #setting pointers
        left_prev.next = prev # left previous node points to right node.
        left_node.next = cur # current points to right after node.
        return dummy_node.next








# root = ListNode(3)
# root.next = ListNode(5)


root = ListNode(1)
root.next = ListNode(2)
root.next.next = ListNode(3)
root.next.next.next = ListNode(4)
root.next.next.next.next = ListNode(5)

solution = Solution()
res = solution.reverseBetween(root, 1,3)
print(res)
