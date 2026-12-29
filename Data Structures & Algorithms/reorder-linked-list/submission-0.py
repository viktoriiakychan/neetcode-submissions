# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr, end = head, head
        prev = None

        while curr.next != None and curr.next.next != None:
            while end.next != None:
                prev = end
                end = end.next
            next = curr.next
            prev.next = None
            curr.next = end
            end.next = next

            curr = next
            end = curr 
                    