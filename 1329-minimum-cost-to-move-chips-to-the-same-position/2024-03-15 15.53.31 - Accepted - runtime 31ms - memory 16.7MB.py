class Solution:
    def minCostToMoveChips(self, position: List[int]) -> int:
      dic = defaultdict(int)
      for p in position:
        dic[p] = dic.get(p, 0) + 1
      
      odd, eve = 0, 0
      
      for k, v in dic.items():
        if k%2: odd += v
        else: eve += v
        
      return min(odd, eve)