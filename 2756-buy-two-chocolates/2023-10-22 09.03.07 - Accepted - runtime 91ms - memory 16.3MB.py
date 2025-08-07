class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
      mn_price = float('inf')
      
      for i in range(len(prices)):
        for j in range(i+1, len(prices)):
          mn_price = min(mn_price, prices[i]+prices[j])
      
      if mn_price > money: return money
      else: return abs(mn_price - money)