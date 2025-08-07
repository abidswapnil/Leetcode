class Solution:
    def isValid(self, s: str) -> bool:
      stack = []
      for i in range(len(s)):
        if len(stack) >= 3 and stack[-3:] == ['a', 'b', 'c']:
          stack = stack[:-3]
        stack.append(s[i])
      
      return stack == ['a', 'b', 'c']