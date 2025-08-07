class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
      dic = defaultdict(list)
      res = []
      
      for i, g in enumerate(groupSizes):
        dic[g] = dic.get(g, []) + [i]
        
      for k, v in dic.items():
        temp = []
        while v:
          temp.append(v.pop(0))
          if len(temp) == k:
            res.append(temp)
            temp = []
      
      return sorted(res, key=lambda x:len(x))