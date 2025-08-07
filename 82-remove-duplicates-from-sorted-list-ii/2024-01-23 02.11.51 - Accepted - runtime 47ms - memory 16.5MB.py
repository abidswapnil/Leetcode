# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        res, s = [], set()
        start = cur = head

        while head:
          if head.val in res: s.add(res.pop())
          elif head.val not in s: res.append(head.val)
          head = head.next

        if not res: return None  

        while res:
          cur.val = res.pop(0)

          if not res: cur.next = None
          else: cur = cur.next

        return start  

