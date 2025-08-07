# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
      store = set(nums)
      res = prev = None
      
      while head:
        if head.val not in store:
          if not prev:
            prev = head
            res = prev
          else:
            prev = head
        
        if prev: 
          prev.next = head.next
          
        head = head.next
          
      return res   
      
        