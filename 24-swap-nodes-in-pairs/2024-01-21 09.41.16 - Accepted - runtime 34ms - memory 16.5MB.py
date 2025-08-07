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
        next_node = head.next
        head.val = next_node.val
        next_node.val = val

        head = head.next.next

      return curr  