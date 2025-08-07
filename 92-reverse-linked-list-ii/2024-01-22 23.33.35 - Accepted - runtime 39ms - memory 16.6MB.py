# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        res, i = [], 1
        start = cur = head

        while head:
          res.append(head.val)
          head = head.next

        res = res[left-1:right]

        while res:
          if left <= i <= right:
            cur.val = res.pop()

          cur = cur.next
          i += 1

        return start       
          

