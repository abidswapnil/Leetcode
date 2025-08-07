# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        i, j, r, n = 0, 1, [], float('inf')

        while head and head.next and head.next.next:
          if head.val > head.next.val < head.next.next.val or head.val < head.next.val > head.next.next.val:
            r.append(i)

          head = head.next  
          i += 1
        
        while j < len(r):
          n = min(n, r[j]-r[j-1])
          j += 1


        return [n, r[-1]-r[0]] if len(r) >= 2 else [-1, -1]   


