from typing import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        odd_list = ListNode(0)
        even_list = ListNode(0)
        odd_cur = odd_list
        even_cur = even_list
        cur = head
        is_odd = True
        while cur:
            if is_odd:
                odd_cur.next = ListNode(cur.val)
                odd_cur = odd_cur.next
                is_odd = False
            else:
                even_cur.next = ListNode(cur.val)
                even_cur = even_cur.next
                is_odd = True
            cur = cur.next
        odd_cur.next = even_list.next
        return odd_list.next

root = ListNode(1)
root.next = ListNode(2)
# root.next.next = ListNode(3)
# root.next.next.next = ListNode(4)
# root.next.next.next.next = ListNode(5)

solution = Solution()
res = solution.oddEvenList(root)
print(res)



