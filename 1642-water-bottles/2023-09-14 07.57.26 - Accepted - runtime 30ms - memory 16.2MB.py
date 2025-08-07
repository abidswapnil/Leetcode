class Solution:
  def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
    empty = numBottles
    res = empty
    while empty >= numExchange:
      q = empty // numExchange
      r = empty % numExchange
      empty = q + r
      
      res +=q
    
    return res
      
s = Solution()
print(s.numWaterBottles(numBottles = 20, numExchange = 4))