class Solution:
    def minLength(self, s: str) -> int:
      abcd, i = ['AB', 'CD'], 0
      
      while i < len(s) -1:
        if s[i:i+2] in abcd:
          s = s[:i]+s[i+2:]
          i -= 1
        else:
          i += 1
      
      return len(s)