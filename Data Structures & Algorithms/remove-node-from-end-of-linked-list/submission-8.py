# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # get the length of the list
        curr = head
        length = 0
        while curr.next != None:
            length+=1
            curr = curr.next
        #print(length+1)

        k = length + 1 - n
        #print(k)
        curr = head
        count = 0
        prev = None
        next = None
        while curr.next != None and count != k:
            prev = curr
            curr = curr.next
            if curr.next:
                next = curr.next
            else:
                next = None
            count+=1
        #print(curr.val)
        #print(prev.val)
        #print(next.val)

        if head == curr:
           next = curr.next

        

        if prev:
            prev.next = next
        else:
            head = next
        curr.next = None



        return head




        