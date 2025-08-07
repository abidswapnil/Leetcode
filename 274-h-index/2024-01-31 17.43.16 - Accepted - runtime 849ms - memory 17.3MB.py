class Solution:
    def hIndex(self, citations: List[int]) -> int:
      citations.sort()
      stack, mx = [], 0
      for n in citations:
        stack += [[n, 1]]
        for j in range(len(stack)-1):
          if n >= stack[j][0]: stack[j][1] += 1
      
      for i,j in stack:
        if i >= j: mx = max(mx, j)
      
      return mx  




# [0,1,3,5,6]        