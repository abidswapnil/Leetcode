class Solution:
    def passThePillow(self, n: int, time: int) -> int:
      stack, t, F = [1], 0, 1
      
      while t < time:
        if len(stack) == n:
          F = not F
        if F:
          stack.append(stack[-1]+1)
        else:
          stack.pop()
          
        if len(stack) == 1:
          F = not F
        t += 1
      
      return stack[-1]
