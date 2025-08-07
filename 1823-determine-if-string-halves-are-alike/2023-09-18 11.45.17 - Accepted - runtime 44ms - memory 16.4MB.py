class Solution:
  def halvesAreAlike(self, s: str) -> bool:
    v = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    r = len(s) // 2
    
    l1 = [alpha for alpha in s[:r] if alpha in v]
    l2 = [alpha for alpha in s[r:] if alpha in v]
    
    return len(l1) == len(l2)


s = Solution()
print(s.halvesAreAlike(s = "textbook"))