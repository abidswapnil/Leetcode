# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        summ = cur = None
        carry = 0

        while l1 is not None or l2 is not None:
          if l1 is not None and l2 is not None: 
            carry, val = divmod(l1.val+l2.val+carry, 10)
            l1 = l1.next
            l2 = l2.next

          elif l1 is not None and l2 is None: 
            carry, val = divmod(l1.val+carry, 10)
            l1 = l1.next

          elif l2 is not None and l1 is None:
            carry, val = divmod(l2.val+carry, 10)
            l2 = l2.next

          dNode = ListNode(val)
          cNode = ListNode(carry)

          if not summ: summ = dNode
          else: cur.next = dNode

          cur = dNode
          
        if carry: cur.next = cNode
        
        return summ