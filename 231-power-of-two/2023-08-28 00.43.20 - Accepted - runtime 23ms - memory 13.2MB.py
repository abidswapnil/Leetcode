class Solution(object):
  def isPowerOfTwo(self, n):
    if n<0:
      return False
    if bin(n).count("1") == 1:
      return True
    return False

s = Solution()
print(s.isPowerOfTwo(n=16))