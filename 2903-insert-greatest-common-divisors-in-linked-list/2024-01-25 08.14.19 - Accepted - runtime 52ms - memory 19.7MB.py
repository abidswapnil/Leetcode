# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_list = curr = head

        while curr and curr.next:
          nextt = curr.next
          gcdNode = ListNode(gcd(curr.val, nextt.val))
          curr.next = gcdNode
          curr = nextt
          gcdNode.next = curr

        return new_list  

