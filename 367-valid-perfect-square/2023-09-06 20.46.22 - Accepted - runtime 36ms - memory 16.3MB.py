class Solution:
  def isPerfectSquare(self, num: int) -> bool:
    res = num**0.5
    return not res - int(res)

s = Solution()
print(s.isPerfectSquare(num = 16))