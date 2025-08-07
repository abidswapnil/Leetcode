class Solution(object):
  def isPowerOfTwo(self, n):
    if n<0:
      return False
    if str(bin(n)).count("1") == 1:
      return True
    else: return False

s = Solution()
print(s.isPowerOfTwo(n=1))