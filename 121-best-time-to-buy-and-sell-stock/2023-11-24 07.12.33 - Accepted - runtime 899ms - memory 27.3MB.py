class Solution:
    def maxProfit(self, prices: List[int]) -> int:
      prev, mx, mn = None, 0, prices[0]
      
      for i in range(len(prices)):
        if prev:
          if prev >= prices[i]:
            mn = min(mn, prices[i])
        d = prices[i] - mn
        mx = max(mx, d)
        prev = prices[i]
      return max(mx, prev - mn)
