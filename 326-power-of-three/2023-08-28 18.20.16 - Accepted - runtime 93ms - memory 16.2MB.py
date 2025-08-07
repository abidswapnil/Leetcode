class Solution:
  def isPowerOfThree(self, n):

    q = n
    while q>=1:
      if q == 1:
        return True
      q = q/3
    return False

s = Solution()
print(s.isPowerOfThree(n=45))