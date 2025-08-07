# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
      curr = head  
      while head is not None and head.next:
        val = head.val
        head.val = head.next.val
        head.next.val = val

        head = head.next.next

      return curr  