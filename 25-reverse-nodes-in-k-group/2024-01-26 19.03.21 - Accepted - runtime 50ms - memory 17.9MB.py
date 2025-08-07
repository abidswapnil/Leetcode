# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
      res, stack = [], []
      rev = curr = None

      while head:
        res += [head.val]
        head = head.next
      
      for i in range(0, len(res), k):
        stack += res[i:i+k][::-1] if len(res[i:i+k]) >= k else res[i:i+k]

      while stack:
        node = ListNode(stack.pop(0))
        if not rev: rev = node 
        else: curr.next = node

        curr = node

      return rev  
