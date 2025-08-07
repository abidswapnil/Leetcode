class Solution(object):
  def hasAlternatingBits(self, n):
    b = bin(n)[2:]
    if '00' in b or '11' in b:
      return False
    return True

s = Solution()
print(s.hasAlternatingBits(n=5))