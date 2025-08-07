# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def spiralMatrix(self, m: int, n: int, head: Optional[ListNode]) -> List[List[int]]:
      matrix, mn = [[-1 for _ in range(n)] for _ in range(m)], min(m, n)
      c, dec, rng, vals, = 0, 0, mn - mn//2, []

      while head is not None:
        vals.append(head.val)
        head = head.next

      if m*n == 1:
        return [vals]  

      while rng > 0:
        ro, col = dec, dec
        
        while col < n - dec - 1 and c < len(vals): 
          matrix[ro][col] = vals[c]
          col += 1
          c += 1
          
        while ro < m - dec - 1 and c < len(vals):
          matrix[ro][col] = vals[c]
          ro += 1
          c += 1
          
        while col > dec and c < len(vals):
          matrix[ro][col] = vals[c]
          col -= 1
          c += 1
        
        while ro > dec and c < len(vals):
          matrix[ro][col] = vals[c]
          ro -= 1
          c += 1

        if m == n and m%2 and rng == 1 and len(vals) == m*n:
          matrix[ro][col] = vals[c]  
          
        dec += 1
        rng -= 1

      return matrix

