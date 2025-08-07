# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
      # very poor solution
      
      stack, res = [], []
      new_list = curr = None

      while head:
        res.append(head.val)
        head = head.next

      for i in range(len(res)):
        while stack and stack[-1] < res[i]:
          stack.pop()
        stack.append(res[i])  

      while stack:
        node = ListNode(stack.pop(0))
        if not new_list: new_list = node  
        else: curr.next = node
        
        curr = node

      return new_list  



