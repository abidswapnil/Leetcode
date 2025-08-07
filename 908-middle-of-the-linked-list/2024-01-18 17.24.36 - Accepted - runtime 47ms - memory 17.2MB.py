# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        c, d = 1, 1

        while cur.next:
          cur = cur.next
          c += 1

        c = c//2 if c%2 else c//2 

        curr = head
        while curr.next:  
          if d == c:
            return curr.next
          curr = curr.next  
          d += 1

        return head 