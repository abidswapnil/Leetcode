class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
      i, s, t = 2, '', n

      while i <= t - 2:
        x = t
        while x > 0:
          x, y = divmod(x, i)
          s += str(y)
        if s != s[::-1]:
          return False
        i += 1
        s = ''
      return True