class Solution:
    def checkIfCanBreak(self, s1: str, s2: str) -> bool:
      s1, s2, b1, b2 = sorted(s1), sorted(s2), 0, 0
      
      for i, j in zip(s1, s2):
        if ord(i) > ord(j):
          b1 += 1
        elif ord(i) < ord(j):
          b2 += 1
          
      return not b1 or not b2