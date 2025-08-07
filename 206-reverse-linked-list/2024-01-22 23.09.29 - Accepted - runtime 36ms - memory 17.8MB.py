# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
      res = []
      start = cur = head

      while head:
        res.append(head.val)
        head = head.next

      while cur and res:
        cur.val = res.pop()
        cur = cur.next

      return start  
