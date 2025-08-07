# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
       lenn, ptr, node = 0, 0, None
       start = curr = head

       while curr is not None:
         lenn += 1
         curr = curr.next
         
       while start is not None:
         if ptr == min(k-1, lenn - k):
           node = start
         elif ptr == max(k-1, lenn - k) and node:
           val = start.val
           start.val = node.val
           node.val = val
           
         start = start.next  
         ptr += 1

       return head 