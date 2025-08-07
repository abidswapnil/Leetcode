class Solution:
    def partitionString(self, s: str) -> int:
      stack, res = [], 0
      for char in s:
        if char in stack:
          res += 1
          stack = []
        stack.append(char)
      return res + 1 if stack else res