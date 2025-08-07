class Solution:
    def captureForts(self, forts: List[int]) -> int:
      i, s, e, mx  = 0, None, None, 0
      
      while i < len(forts):
        if forts[i] == 1:
          s = i
        elif forts[i] == -1:
          e = i
        i +=1
        if s is not None and e is not None:
          mx = max(mx, abs(s-e)-1)
          s, e = None, None
          i -= 1
      return mx