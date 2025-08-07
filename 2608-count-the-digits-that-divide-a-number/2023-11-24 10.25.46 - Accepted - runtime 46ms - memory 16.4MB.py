class Solution:
    def countDigits(self, num: int) -> int:
      c = 0
      for d in str(num):
        if not num%int(d):
          c += 1
      return c