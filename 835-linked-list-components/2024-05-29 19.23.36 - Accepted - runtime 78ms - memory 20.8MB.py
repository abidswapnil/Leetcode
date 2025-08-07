# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: Optional[ListNode], nums: List[int]) -> int:
      nums = set(nums)
      ans = 0 
      flag = True

      while head:
        if flag and head.val in nums:
          ans += 1
          flag = False
        elif head.val not in nums:
          flag = True  
        head = head.next
      return ans      
          

        