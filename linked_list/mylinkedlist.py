class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def generate_single_linked_list(list):
    if not list: return None
    dummy = ListNode(0)
    cur = dummy
    for val in list:
        cur.next = ListNode(val)
        cur = cur.next
    return  dummy.next

def generate_list_from_singly_linked_list(head):
    if not head: return []
    data_list = []
    cur = head
    while cur:
        data_list.append(cur.val)
        cur = cur.next
    return data_list

def compare_singly_linked_list_result(head, exp_list):
     act_list = generate_list_from_singly_linked_list(head)
     if act_list == exp_list:
         print(f"Success: act_list: {act_list}")
     else:
         print(f"Failed: exp_list: {exp_list} and act_list: #{act_list}")

