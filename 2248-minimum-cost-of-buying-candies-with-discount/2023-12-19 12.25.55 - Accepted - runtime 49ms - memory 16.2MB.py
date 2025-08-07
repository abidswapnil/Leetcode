class Solution:
    def minimumCost(self, cost: List[int]) -> int:
      cost.sort(reverse=True)
      l = len(cost)
      s, i = 0, 0
      
      if l <= 2:
        return sum(cost)
      
      while i < l:
        s += sum(cost[i:i + 2])
        i += 3
      
      return s