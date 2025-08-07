class Solution:
  def divide(self, dividend: int, divisor: int) -> int:
    if divisor != 0:
      res =  int(dividend/divisor)
      if res < -2**31:
        return -2**31
      elif res > 2**31-1:
        return 2**31 -1
      else:
        return res
      

s = Solution()
print(s.divide(dividend = -2147483647, divisor = -1))