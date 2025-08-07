class Solution:
    def memLeak(self, memory1: int, memory2: int) -> List[int]:
      i = 0
      res = [i, memory1, memory2]
      mx = max(res[1], res[2])
      
      while mx > i:
        i += 1

        mx = max(res[1], res[2])
        if mx >= i:
          if mx == res[1]:
            res[1] -= i
          else:
            res[2] -= i
        else:
          break

        
        res[0] = i
        
      res[0] += 1    
      return res