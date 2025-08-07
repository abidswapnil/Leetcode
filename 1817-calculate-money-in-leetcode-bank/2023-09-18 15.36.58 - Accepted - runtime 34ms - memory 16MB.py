class Solution:
  def totalMoney(self, n: int) -> int:
    total,i,j = 0,0,0
    while n > 0:
      if n >= 7:
        total += 28 + i
        j += 1
      elif n < 7:
        total += n*(n+1) // 2 + j*n
        return total
      n -= 7
      i += 7
    return total
    
  
s = Solution()
print(s.totalMoney(n=175))