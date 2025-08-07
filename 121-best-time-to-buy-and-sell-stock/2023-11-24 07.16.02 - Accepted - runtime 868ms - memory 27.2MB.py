class Solution:
    def maxProfit(self, prices: List[int]) -> int:
      prev, mx, mn = None, 0, prices[0]
      
      for p in prices:
        if prev:
          if prev >= p:
            mn = min(mn, p)
        
        d = p - mn
        mx = max(mx, d)
        prev = p
        
      return max(mx, prev - mn)
