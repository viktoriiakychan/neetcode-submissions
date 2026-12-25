# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 or not list2:
            return list1 or list2

        curr, curr2 = (list1, list2) if list1.val <= list2.val else (list2, list1)
        head = curr                  

        while curr.next and curr2:
            if curr.next.val > curr2.val:
                temp = curr.next      # 1. remember the 4
                curr.next = curr2     # 2. point 1 at the 2
                curr2 = temp          # 3. curr2 is now the 4
            curr = curr.next

        if not curr.next:
            curr.next = curr2
        return head

