class Solution:
  def countBalls(self, lowLimit: int, highLimit: int) -> int:
    map = {}
    for i in range(lowLimit, highLimit+1):
      x = sum([int(n) for n in list(str(i))])
      map[x] = map.get(x, 0) + 1
      
    return max(map.values())


s = Solution()
print(s.countBalls(lowLimit = 1, highLimit = 10))