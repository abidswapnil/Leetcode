# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        start = curr = head                        # curr is always the zero node

        while head is not None:
          head = head.next                         # head is at non-zero node
          summ = 0                                 # Initialize the sum  

          while head and head.val:                 
            summ += head.val                        # adding value of the non-zero node 
            head = head.next                        # and moving head until it's zero again 

          curr.val = summ                           # replacing zero node value with summ

          # next head is at next zero node, check if there is any non-zero node next to head
          if head and head.next: curr.next = head   # if true connect current to head  
          else:curr.next = None                     # else connect current to None

          curr = head                               # shift the curr pointer to head 

        return start        

            
