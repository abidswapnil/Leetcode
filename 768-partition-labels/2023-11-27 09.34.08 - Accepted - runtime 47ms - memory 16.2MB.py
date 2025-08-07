class Solution:
    def partitionLabels(self, s: str) -> List[int]:
      res, map, b, e = [], {}, 0, 0
      
      for i, j in enumerate(s):
        map[j] = map.get(j, []) + [i]
        
      for i in map:
        l = len(map[i]) - 1
        
        if map[i][0] > e:
          e = map[i][0]
          res.append(len(s[b:e]))
          b = e
          
        b, e = min(map[i][0], b), max(map[i][l], e)
        
      res.append(len(s[b:e+1]))
      return res