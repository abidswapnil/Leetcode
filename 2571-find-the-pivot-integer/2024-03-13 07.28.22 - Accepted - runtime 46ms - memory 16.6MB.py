class Solution:
    def pivotInteger(self, n: int) -> int:
      res = [n + 1 for n in range(n)]
      if len(res) == 1: return res[0]
      
      l, r = 0, len(res) - 1
      lSum, rSum = res[l], res[r]
      
      while l < r:
        if lSum >= rSum:
          r -= 1
          rSum += res[r]
        if lSum <= rSum:
          l += 1
          lSum += res[l]
          
        if lSum == rSum and l == r:
          return res[l]
      
      return -1