class Solution:
    def isPowerOfFour(self, n: int) -> bool:
      q = n
      while q>=1:
        if q == 1:
          return True
        q = q/4
      return False
s = Solution()
print(s.isPowerOfFour(n=16))
