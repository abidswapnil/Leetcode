class Solution:
  def numberOfSteps(self, num: int) -> int:
    c = 0
    while num > 0:
      if not num % 2:
        num //= 2
      else: num -=1
      c+=1
    return c

s = Solution()
print(s.numberOfSteps(num = 8))