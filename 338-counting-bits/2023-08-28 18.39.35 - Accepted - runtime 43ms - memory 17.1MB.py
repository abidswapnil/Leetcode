class Solution(object):
  def countBits(self, n):
    return [bin(i).count("1") for i in range(n+1)]
  
s = Solution()
print(s.countBits(n = 2))