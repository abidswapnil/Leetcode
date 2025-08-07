# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_list = curr = None

        while head is not None and head.next:
          summ = 0
          if not head.val:
            head = head.next
            while head and head.val:
              summ += head.val
              head = head.next
            new_node = ListNode(summ)

            if new_list is None:
              new_list = new_node
            elif curr:
              curr.next = new_node  
            curr = new_node
            
        return new_list         

            
