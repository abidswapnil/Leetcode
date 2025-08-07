# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

      res, lenn = [], 0
      out = cur = None

      while head:
        res.append(head.val)
        lenn += 1
        head = head.next

      if lenn: k %= lenn
      for _ in range(k):
        if res: res.insert(0, res.pop())

      while res:
        node = ListNode(res.pop(0))
        if not out: out = node
        else: cur.next = node

        cur = node

      return out    
