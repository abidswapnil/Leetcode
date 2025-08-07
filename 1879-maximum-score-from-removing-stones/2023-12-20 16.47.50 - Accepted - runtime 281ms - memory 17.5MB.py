class Solution:
    def maximumScore(self, a: int, b: int, c: int) -> int:
      s, score = [a,b,c], 0      
      s.sort(reverse=True)
      
      while len(s) >= 2:
        score += 1
        s[0] -= 1
        s[1] -= 1
        s.sort(reverse=True)
        while s and not s[-1]:
          s.pop()
        lenn = len(s)
      
      return score