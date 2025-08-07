# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        rev, end = None, None
        curr = head

        while curr:
          nextt = curr.next
          curr.next = rev
          rev = curr
          curr = nextt

        start, carry = rev, 0  
        
        while start:
          val = start.val
          start.val = (2*val+carry)%10
          carry = (2*val+carry)//10
          if not start.next: 
            end = start
          start = start.next

        cNode = ListNode(carry)
        if carry: end.next = cNode
        
        
        out = None

        while rev:
          nextt = rev.next
          rev.next = out
          out = rev
          rev = nextt

        return out   