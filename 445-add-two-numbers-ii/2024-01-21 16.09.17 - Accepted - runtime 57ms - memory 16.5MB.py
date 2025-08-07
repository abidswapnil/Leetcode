# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1, n2 = '', ''
        res = curr = None

        while l1 is not None:
          n1 += str(l1.val)
          l1 = l1.next

        while l2 is not None:
          n2 += str(l2.val)
          l2 = l2.next

        for n in str(int(n1) + int(n2)):
          node = ListNode(int(n))
          if not curr: res = node
          else: curr.next = node

          curr = node

        return res  

