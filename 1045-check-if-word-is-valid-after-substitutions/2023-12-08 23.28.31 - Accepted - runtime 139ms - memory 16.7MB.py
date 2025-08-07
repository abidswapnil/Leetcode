class Solution:
    def isValid(self, s: str) -> bool:
      stack = []
      for i in range(len(s)):
        if stack[-3:] == ['a', 'b', 'c']:
          stack = stack[:-3]
        stack.append(s[i])
      
      return stack == ['a', 'b', 'c']