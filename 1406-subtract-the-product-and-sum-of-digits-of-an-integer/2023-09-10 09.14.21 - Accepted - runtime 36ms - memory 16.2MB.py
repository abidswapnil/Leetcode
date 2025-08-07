class Solution:
  def subtractProductAndSum(self, n: int) -> int:
    res = list(str(n))
    product, sum = 1, 0
    
    for digit in res:
      product *= int(digit)
      sum += int(digit)
      
    return product - sum
    
    
s = Solution()
print(s.subtractProductAndSum(n=4421))