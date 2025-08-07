class Solution:
  def isPowerOfThree(self, n):
    if n < 1:
      return False
    if n == 1:
      return True
    q = n

    while q>=1 :
      q = q/3
      if q == 1:
        return True
    return False

s = Solution()
print(s.isPowerOfThree(n=14348908))