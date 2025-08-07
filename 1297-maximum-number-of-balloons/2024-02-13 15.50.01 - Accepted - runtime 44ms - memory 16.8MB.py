class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
      c, C, stack = Counter(text),Counter('balloon'), []
      for t in 'balloon':
        stack += [c[t]//C[t]]
        
      return min(stack)
