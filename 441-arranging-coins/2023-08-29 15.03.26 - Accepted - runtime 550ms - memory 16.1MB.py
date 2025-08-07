class Solution:
  def arrangeCoins(self, n: int) -> int:
    x = 0
    res = 0

    if n == 1:
      return 1

    for i in range(1,n):
        x += i
        if x <= n:
          res = i
        else: break
    return res

s = Solution()
print(s.arrangeCoins(n=5))