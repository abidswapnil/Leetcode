# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
          return None
        
        start = odd = head                    # odd node started from first node
        curr = even = head.next               # even node started from second node

        # running a loop until we have odd node and even node, eventually
        # odd ptr will be at last odd node and even ptr will be at last even node

        while odd.next and even.next:           
          odd_next = odd.next.next             # store every next odd node while iterating           
          even_next = even.next.next           # store every next even node while iterating  

          odd.next = odd_next                  # current odd node is pointing next odd node 
          even.next = even_next                # current even node is pointing next even node

          odd = odd_next                       # shift odd pointer to next odd node 
          even = even_next                     # shift even pointer to next even node 
        
        # curr is still at first even node and out odd pointer has reached at last odd node
        odd.next = curr                        # list of odd nodes is pointing list of even nodes

        return start   

