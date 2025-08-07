# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: Optional[ListNode]) -> List[int]:
      curr = head
      temp, stack = [], []

      # Traverse the linked list and store the values in a temporary list
      while curr:
        temp.append(curr.val)
        curr = curr.next

      # Process the temporary list
      for i in range(len(temp)):
        # Compare the current value with the top value in the stack
        # If the current value is greater, update the corresponding value in temp
        while stack and stack[-1][0] < temp[i]:
          temp[stack.pop()[1]] = temp[i]
        # Add the current value and its index to the stack
        stack.append([temp[i], i])
        # Reset the current value in temp to 0
        temp[i] = 0

      # Return the modified temporary list
      return temp
  
          
