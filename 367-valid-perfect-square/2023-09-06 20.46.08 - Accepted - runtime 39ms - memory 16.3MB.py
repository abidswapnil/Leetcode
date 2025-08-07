class Solution:
  def isPerfectSquare(self, num: int) -> bool:
    return not num**0.5 - int(num**0.5)

s = Solution()
print(s.isPerfectSquare(num = 16))