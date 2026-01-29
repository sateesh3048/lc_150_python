from typing import Optional



# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True
        #step1: slow reach mid point
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #step2: Now reverse second half of linked list.

        cur_node = slow
        if fast: # odd length → skip middle
            cur_node = cur_node.next

        second_half = self.reverse(cur_node)

        #step3: compare nodes from head and second_half until second_half is empty.
        #Note: Still middle node is pointing to second_half. but second_half end node is null. So we have to iterate till  second_half end node is null.
        first_half = head
        second_copy = second_half
        while second_half:
            if first_half.val != second_half.val:
                #reversing second half of link to maintain original order
                self.reverse(second_copy)
                return False
            first_half = first_half.next
            second_half = second_half.next

        # reversing second half of link to maintain original order
        self.reverse(second_copy)
        return True

    def reverse(self, root: Optional[ListNode]):
        prev = None
        cur = root
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev

        #comparision step starts now
root = ListNode(1)
root.next = ListNode(2)
root.next.next = ListNode(3)
root.next.next.next = ListNode(2)
root.next.next.next.next = ListNode(1)

solution = Solution()
print(solution.isPalindrome(root))



