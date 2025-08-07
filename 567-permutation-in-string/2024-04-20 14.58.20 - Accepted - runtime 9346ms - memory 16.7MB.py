class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
      l = len(s1)
      
      for i in range(len(s2)-l+1):
        x = sorted(s2[i:i+l])
        if sorted(s2[i:i+l]) == sorted(s1):
          return True
        
      return False