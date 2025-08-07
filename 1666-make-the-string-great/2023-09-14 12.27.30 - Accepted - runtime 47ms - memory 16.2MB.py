class Solution:
  def makeGood(self, s: str) -> str:
    stack = []
    for c in s:
      if stack and c.isupper():
        stack.pop() if c.lower() == stack[-1] else stack.append(c)
      elif stack and c.islower():
        stack.pop() if c.upper() == stack[-1] else stack.append(c)
      else: stack.append(c)
    
    return ''.join(stack)
s = Solution()
print(s.makeGood(s = "s"))