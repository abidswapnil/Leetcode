# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
          return None
        
        start = odd = head
        curr = even = head.next

        while odd.next and odd.next and even.next and even.next:
          odd_next = odd.next.next
          even_next = even.next.next

          odd.next = odd_next
          even.next = even_next

          odd = odd_next
          even = even_next

        odd.next = curr

        return start   

