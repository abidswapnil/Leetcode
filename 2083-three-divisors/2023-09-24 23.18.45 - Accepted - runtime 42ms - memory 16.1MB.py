class Solution:
  def isThree(self, n: int) -> bool:
    stack = []
    for i in range(1, n+1):
      div = n // i
      if not n % i:
        stack.append(div)
    return len(stack) == 3

s = Solution()
print(s.isThree(n=25))