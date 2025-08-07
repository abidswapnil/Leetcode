# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        i, r = 0, []

        while head and head.next and head.next.next:
          if head.val > head.next.val < head.next.next.val or head.val < head.next.val > head.next.next.val:
            r.append(i)

          head = head.next  
          i += 1
        
        if len(r) < 2: return [-1, -1]

        minDist = min([r[j]-r[j-1] for j in range(1, len(r))])
        maxDist = r[-1]-r[0]

        return [minDist, maxDist]  


