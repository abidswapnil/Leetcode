class Solution:
  def areAlmostEqual(self, s1: str, s2: str) -> bool:
    c = 0
    if sorted(s1) == sorted(s2):
      if s1 == s2:
        return True
      for i,j in zip(s1, s2):
        if i != j:
          c +=1
      return c == 2
    return False
    
s = Solution()
print(s.areAlmostEqual(s1 = "bankb", s2 = "kannb"))
