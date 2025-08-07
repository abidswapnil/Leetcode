# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        start = curr = head
        lenn, c = 0, 0

        while curr:
          lenn += 1
          curr = curr.next

        if lenn == 1: return None  
        
        while start and start.next:
          c += 1
          if c == lenn//2:
            nextt = start.next.next
            start.next = nextt
          
          start = start.next

        return head     