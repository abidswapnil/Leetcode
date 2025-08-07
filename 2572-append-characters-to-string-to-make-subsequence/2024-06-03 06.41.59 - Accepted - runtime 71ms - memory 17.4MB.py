class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
      ans, l = 0, len(t)
      
      i, j = 0, 0
      
      while i < len(s) and j < len(t):
        if s[i] == t[j]:
          j += 1
        i += 1
        
      return l-j