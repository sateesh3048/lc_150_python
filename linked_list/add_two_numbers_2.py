# Definition for singly-linked list.
from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
      dummy = ListNode(0)
      cur = dummy
      cary = 0
      while l1 or l2 or cary:
          n1 = l1.val if l1 else 0
          n2 = l2.val if l2 else 0
          sum = n1 + n2 + cary
          rem = sum % 10
          cary = sum // 10
          cur.next = ListNode(rem)
          cur = cur.next
          if l1: l1 = l1.next
          if l2: l2 = l2.next
      return dummy.next





root = ListNode(9)
# root.next = ListNode(4)
# root.next.next = ListNode(3)

root1 = ListNode(9)
# root1.next = ListNode(6)
# root1.next.next = ListNode(4)

solution = Solution()
res = solution.addTwoNumbers(root, root1)
print(res)

