class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
      dic = defaultdict(list)
      res = []
      
      for i, g in enumerate(groupSizes):
        dic[g] = dic.get(g, []) + [i]
        
      for k, v in dic.items():
        i = 0
        while i < len(v):
          res.append(v[i:i+k])
          i += k
      
      return res