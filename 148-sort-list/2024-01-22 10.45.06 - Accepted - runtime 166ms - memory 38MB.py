# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        res = []
        curr = head
        new = start = None

        while curr:
          res.append(curr.val)
          curr = curr.next

        res.sort()

        for n in res:
          node = ListNode(n)
          if not start: new = node
          else: start.next = node

          start = node
 
        return new 