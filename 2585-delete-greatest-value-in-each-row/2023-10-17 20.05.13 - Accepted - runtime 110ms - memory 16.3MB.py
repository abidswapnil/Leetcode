class Solution:
    def deleteGreatestValue(self, grid: List[List[int]]) -> int:
      s, stack, check = 0, [], True
      
      while check:
        for r in grid:
          r.sort()
          stack.append(r[-1])
          r.pop()
          check = r
        s += max(stack)
        stack = []
        
      return s