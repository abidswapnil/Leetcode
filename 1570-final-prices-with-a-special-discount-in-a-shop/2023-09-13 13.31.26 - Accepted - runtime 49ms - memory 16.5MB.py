class Solution:
  def finalPrices(self, prices: list[int]) -> list[int]:
    output = []
    
    for i in range(len(prices)-1):
      for j in range(i+1, len(prices)):
        if prices[i] >= prices[j]:
          output.append(prices[i] - prices[j])
          break
        elif j == len(prices) - 1:
          output.append(prices[i])
    output.append(prices[-1])
    return output
s = Solution()
print(s.finalPrices(prices = [9,9,10]))
