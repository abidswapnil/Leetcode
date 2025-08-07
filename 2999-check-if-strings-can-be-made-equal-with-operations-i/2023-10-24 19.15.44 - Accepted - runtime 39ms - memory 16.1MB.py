class Solution:
    def canBeEqual(self, s1: str, s2: str) -> bool:
      i = 0
      S1 = list(s1)
      
      while i < len(s1)-2:
        if s1[i] != s2[i]:
          S1[i], S1[i+2] = S1[i+2], S1[i]
        i += 1
        
      return ''.join(S1) == s2