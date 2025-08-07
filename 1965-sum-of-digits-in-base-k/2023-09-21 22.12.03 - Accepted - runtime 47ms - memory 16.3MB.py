class Solution:
  def sumBase(self, n: int, k: int) -> int:
    d = n // k
    r = n % k
    s = str(r)
    while d > 0:
      s += str(d % k)
      d = d // k
    
    return sum([int(n) for n in s])
         
s = Solution()
print(s.sumBase(n = 42, k = 2))