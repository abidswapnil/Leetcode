# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseEvenLengthGroups(self, head: Optional[ListNode]) -> Optional[ListNode]:
        start, res, new = head, [], None

        while head:
          res.append(head.val)
          head = head.next
        
        i, inc, temp = 0, 1, []
        while i < len(res):
          temp.append(res[i:i+inc])

          i += inc  
          inc += 1

        temp = [x[::-1] if not len(x)%2 else x for x in temp]
        temp = [x for y in temp for x in y]

        for n in temp:
          node = ListNode(n)
          if not new: new = node
          else: start.next = node

          start = node

        return new   





