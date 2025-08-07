class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
      if sum(costs) <= coins:
        return len(costs)
      
      costs.sort()
      cnt = 0
      
      for c in costs:
        if coins >= c:
          coins -= c
          cnt += 1
      return cnt