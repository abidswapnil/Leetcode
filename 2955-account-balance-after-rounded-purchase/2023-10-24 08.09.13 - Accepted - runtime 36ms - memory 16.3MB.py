class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
      a, b = purchaseAmount % 10, purchaseAmount / 10
      return 100 - math.ceil(b)*10 if a>=5 else 100 - math.floor(b)*10
