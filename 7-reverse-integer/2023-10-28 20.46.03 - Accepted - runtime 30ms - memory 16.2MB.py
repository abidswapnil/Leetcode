class Solution:
    def reverse(self, x: int) -> int:
      stack = ['-']
      y = str(x)
      z = y[::-1]
      if x < 0:
        for i in range(len(z)-1):
          stack.append(z[i])
        res = int(''.join(stack))
        return res if -2**31 <res< 2**31-1 else 0
      return int(z) if -2**31 <int(z)< 2**31-1 else 0