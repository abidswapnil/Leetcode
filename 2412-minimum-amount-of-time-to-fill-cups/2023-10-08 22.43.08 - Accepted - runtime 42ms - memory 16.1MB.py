class Solution:
    def fillCups(self, amount: List[int]) -> int:
      amount.sort()
      s = sum(amount[:2])
      su = sum(amount)
      if s > amount[-1]:
        if su % 2:
          return su // 2 + 1
        else: return su // 2
      
      else: return amount[-1]