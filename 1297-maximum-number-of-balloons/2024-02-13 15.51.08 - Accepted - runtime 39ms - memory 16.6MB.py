class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
      c, C, mn = Counter(text),Counter('balloon'), float('inf')
      for t in 'balloon':
        mn = min(mn, c[t]//C[t])
        
      return mn
