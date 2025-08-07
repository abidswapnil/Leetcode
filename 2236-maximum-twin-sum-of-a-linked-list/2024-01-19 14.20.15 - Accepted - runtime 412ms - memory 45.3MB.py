# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
      temp, max_sum = [], 0 
      while head:
        temp.append(head.val)
        head = head.next

      for i in range(len(temp)//2):
         max_sum = max(max_sum, temp[i]+ temp[-i-1])

      return max_sum   
