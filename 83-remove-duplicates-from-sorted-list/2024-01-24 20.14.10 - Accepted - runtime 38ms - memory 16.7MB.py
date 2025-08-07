# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None: return None

        start = slow = cur = head
        fast = head.next

        while fast is not None:
          if slow.val != fast.val:
            slow.next = fast
            slow = fast
          fast = fast.next  
          
        slow.next = None
        return start   

