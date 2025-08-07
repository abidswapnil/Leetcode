class Solution:
    def isValid(self, s: str) -> bool:
      stack, seq = [], ['a', 'b', 'c']
      
      for i in range(len(s)):
        if stack[-3:] == seq:
          stack = stack[:-3]
        stack.append(s[i])
      
      return stack == seq