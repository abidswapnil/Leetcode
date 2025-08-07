# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: Optional[ListNode]) -> List[int]:
      curr = head
      temp, stack = [], []

      while curr:
        temp.append(curr.val)
        curr = curr.next

      for i in range(len(temp)):
        while stack and stack[-1][0] < temp[i]:
          temp[stack.pop()[1]] = temp[i]
        stack.append([temp[i], i])
        temp[i] = 0

      return temp      
          
