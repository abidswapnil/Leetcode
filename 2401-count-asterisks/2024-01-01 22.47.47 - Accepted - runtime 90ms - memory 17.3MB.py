class Solution:
    def countAsterisks(self, s: str) -> int:
      c, res = 0, 0
      
      for ch in s:
        if c and ch == '|':
          c -= 1
        elif ch == '|':
          c += 1
        if not c and ch == '*' :
          res += 1
      return res  