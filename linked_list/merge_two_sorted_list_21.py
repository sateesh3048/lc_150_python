from typing import  Optional
from mylinkedlist import generate_single_linked_list
from mylinkedlist import  generate_list_from_singly_linked_list
from mylinkedlist import  compare_singly_linked_list_result
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        l3 = dummy = ListNode(0)
        while list1 and list2:
            if list1.val <= list2.val:
                l3.next = list1
                list1 = list1.next
            else:
                l3.next = list2
                list2 = list2.next
            l3 = l3.next
        l3.next = list1 if list1 else  list2
        return  dummy.next

solution = Solution()
#Tc1
list1 = generate_single_linked_list([1,2,4])
list2 = generate_single_linked_list([1,3,4])
res_head =solution.mergeTwoLists(list1, list2)
compare_singly_linked_list_result(res_head, [1,1,2,3,4,4])

#Tc2
list1 = generate_single_linked_list([])
list2 = generate_single_linked_list([])
res_head =solution.mergeTwoLists(list1, list2)
compare_singly_linked_list_result(res_head, [])

#Tc3
list1 = generate_single_linked_list([1])
list2 = generate_single_linked_list([])
res_head =solution.mergeTwoLists(list1, list2)
compare_singly_linked_list_result(res_head, [1])

#Tc4
list1 = generate_single_linked_list([])
list2 = generate_single_linked_list([4])
res_head =solution.mergeTwoLists(list1, list2)
compare_singly_linked_list_result(res_head, [4])

#Tc5
list1 = generate_single_linked_list([4])
list2 = generate_single_linked_list([4])
res_head =solution.mergeTwoLists(list1, list2)
compare_singly_linked_list_result(res_head, [4,4])
