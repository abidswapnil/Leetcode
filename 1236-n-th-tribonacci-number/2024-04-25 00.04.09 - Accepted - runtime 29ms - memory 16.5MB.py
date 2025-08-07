class Solution:
    def tribonacci(self, n: int) -> int:
      res = [0, 1, 1]
      l, r = 0, 2
      s = sum(res)
      
      if n < 3: return res[n]
      
      for _ in range(n-2):
        res.append(s)
        s -= res[l]
        r += 1
        s += res[r]
        l += 1
      
      return res[-1]