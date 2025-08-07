class Solution:
  def twoCitySchedCost(self, costs: list[list[int]]) -> int:
     map = defaultdict()
     for i in range(len(costs)):
       map[i] = costs[i][0] - costs[i][1]
     
     keys = list(map.keys())
     keys.sort(key=lambda x:map[x])
     
     i, j = 0, len(keys) - 1
     
     ans = 0
     while i < j:
       ans += costs[keys[i]][0] + costs[keys[j]][1]
       i += 1
       j -= 1
      
     return ans