# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_list = curr = head

        while curr and curr.next:
          gcdNode = ListNode(gcd(curr.val, curr.next.val))
          next_node = curr.next
          curr.next = gcdNode
          curr = next_node
          gcdNode.next = curr

        return new_list  

