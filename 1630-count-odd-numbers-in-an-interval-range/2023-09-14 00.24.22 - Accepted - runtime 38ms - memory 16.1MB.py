import math
class Solution:
  def countOdds(self, low: int, high: int) -> int:
    if not low % 2 and not high % 2:
      res = (high - low) // 2
    else: res = (high - low) // 2 + 1
    return res

s = Solution()
print(s.countOdds(low = 800445804, high = 979430543))
