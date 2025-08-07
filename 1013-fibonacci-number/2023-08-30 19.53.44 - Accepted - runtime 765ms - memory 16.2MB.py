class Solution:
  def fib(self, n: int) -> int:
    if n == 1:
      return 1
    if n == 0:
      return 0
    return s.fib(n-2) + s.fib(n-1)

s = Solution()
print(s.fib(n=30))