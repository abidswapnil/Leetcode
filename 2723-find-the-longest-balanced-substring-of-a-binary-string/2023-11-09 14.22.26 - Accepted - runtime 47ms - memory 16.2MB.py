class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
      z, o, mx, prev = 0, 0, 0, None
      
      if len(s) == 1:
        return 0
      
      for d in s:
        if prev and prev == '1' and d == '0':
          z, o = 0, 0
        if d == '0':z += 1
        else: o += 1
        if z >= o:
          mx = max(mx, 2*o)
        
        prev = d
      return mx