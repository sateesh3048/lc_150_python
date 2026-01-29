# Definition for singly-linked list.
from typing import Optional
from mylinkedlist import generate_single_linked_list
from mylinkedlist import compare_singly_linked_list_result
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
       min = min_head = ListNode(0)
       max = max_head = ListNode(0)
       cur = head
       while cur:
           if cur.val < x :
               min.next = cur
               min = min.next
           else:
               max.next = cur
               max = max.next
           cur = cur.next
       max.next = None # Avoid infinite loop
       min.next = max_head.next
       return min_head.next

solution = Solution()
#Tc:1
head = generate_single_linked_list([1,4,3,2,5,2])
act_res = solution.partition(head, 3)
compare_singly_linked_list_result(act_res, [1,2,2,4,3,5])

#Tc:2
head = generate_single_linked_list([2,1])
act_res = solution.partition(head, 2)
compare_singly_linked_list_result(act_res, [1,2])

#Tc:3
head = generate_single_linked_list([10])
act_res = solution.partition(head, 3)
compare_singly_linked_list_result(act_res, [10])

#Tc:4
head = generate_single_linked_list([1])
act_res = solution.partition(head, 3)
compare_singly_linked_list_result(act_res, [1])

#Tc:5
head = generate_single_linked_list([4,1])
act_res = solution.partition(head, 3)
compare_singly_linked_list_result(act_res, [1,4])

#Tc:6
head = generate_single_linked_list([1,4])
act_res = solution.partition(head, 5)
compare_singly_linked_list_result(act_res, [1,4])
