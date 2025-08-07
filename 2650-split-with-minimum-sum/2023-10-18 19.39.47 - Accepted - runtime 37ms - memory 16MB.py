class Solution:
    def splitNum(self, num: int) -> int:
      res = [d for d in str(num)]
      res.sort()
      l, r= '', ''
      
      for i in range(len(res)):
        if i%2: l += res[i]
        else: r += res[i] 
      
      return int(l) + int(r)