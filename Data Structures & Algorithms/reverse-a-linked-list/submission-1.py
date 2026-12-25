# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prevNode = None
        curr = head # 0

        while curr != None:
            nextNode = curr.next # 1 #2
            curr.next = prevNode # None

            prevNode = curr # prev = 0
            curr = nextNode # curr = 1 ?

        return prevNode



        

        

